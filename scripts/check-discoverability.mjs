import { readFile } from "node:fs/promises";
import { resolve } from "node:path";

const ORIGIN = "https://aaramora-platform.noa660219.workers.dev";
const PAGES = [
  "index.html", "get-help.html", "wellbeing.html", "tools.html",
  "check-ins.html", "relationships.html", "relationship-reflections.html",
  "relationship-glossary.html", "reading-library.html", "faith-and-wisdom.html",
  "yoga-and-breath.html", "gentle-activities.html", "access-map.html",
  "trust.html", "privacy.html", "about.html",
  "womens-health.html", "research.html", "community.html"
];
const DRAFTS = new Set(["womens-health.html", "research.html", "community.html"]);
const failures = [];

function decodeEntities(value = "") {
  return value
    .replace(/&amp;/gi, "&")
    .replace(/&quot;/gi, '"')
    .replace(/&#39;|&#x27;/gi, "'")
    .replace(/&lt;/gi, "<")
    .replace(/&gt;/gi, ">")
    .replace(/&nbsp;/gi, " ");
}

function parseAttributes(tag) {
  const attributes = {};
  const pattern = /([a-zA-Z_:][\w:.-]*)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))/g;
  for (const match of tag.matchAll(pattern)) {
    attributes[match[1].toLowerCase()] = decodeEntities(match[2] ?? match[3] ?? match[4] ?? "");
  }
  return attributes;
}

function metaValue(html, key, attribute = "name") {
  for (const tag of html.matchAll(/<meta\b[^>]*>/gi)) {
    const attrs = parseAttributes(tag[0]);
    if ((attrs[attribute] || "").toLowerCase() === key.toLowerCase()) return attrs.content || "";
  }
  return "";
}

function linkValue(html, relation) {
  for (const tag of html.matchAll(/<link\b[^>]*>/gi)) {
    const attrs = parseAttributes(tag[0]);
    const rels = (attrs.rel || "").toLowerCase().split(/\s+/);
    if (rels.includes(relation.toLowerCase())) return attrs.href || "";
  }
  return "";
}

function plainText(html) {
  return decodeEntities(html.replace(/<[^>]*>/g, " ").replace(/\s+/g, " ")).trim();
}

function routeFor(page) {
  return page === "index.html" ? "/" : "/" + page.replace(/\.html$/i, "");
}

function fail(message) {
  failures.push(message);
}

const titles = new Map();
const descriptions = new Map();
const expectedIndexableUrls = [];

for (const page of PAGES) {
  let html;
  try {
    html = await readFile(resolve(process.cwd(), page), "utf8");
  } catch {
    fail(page + ": file is missing");
    continue;
  }

  const expectedCanonical = ORIGIN + routeFor(page);
  const title = decodeEntities((html.match(/<title\b[^>]*>([\s\S]*?)<\/title>/i) || [])[1] || "").trim();
  const description = metaValue(html, "description");
  const canonical = linkValue(html, "canonical");
  const h1Matches = [...html.matchAll(/<h1\b[^>]*>([\s\S]*?)<\/h1>/gi)];
  const h1 = h1Matches.length ? plainText(h1Matches[0][1]) : "";
  const isDraft = DRAFTS.has(page);
  const robots = metaValue(html, "robots");

  if (!title) fail(page + ": missing page title");
  else if (titles.has(title)) fail(page + ": title duplicates " + titles.get(title));
  else titles.set(title, page);

  if (description.length < 40 || description.length > 220) {
    fail(page + ": meta description must be a useful page-specific summary (40–220 characters); found " + description.length);
  } else if (descriptions.has(description)) {
    fail(page + ": meta description duplicates " + descriptions.get(description));
  } else {
    descriptions.set(description, page);
  }

  if (canonical !== expectedCanonical) fail(page + ": canonical must be " + expectedCanonical);
  if (h1Matches.length !== 1 || !h1) fail(page + ": expected exactly one non-empty H1");

  if (isDraft) {
    if (!/noindex/i.test(robots)) fail(page + ": draft page must remain noindex");
  } else {
    expectedIndexableUrls.push(expectedCanonical);

    const social = [
      ["og:type", "property"], ["og:site_name", "property"], ["og:title", "property"],
      ["og:description", "property"], ["og:url", "property"], ["og:image", "property"],
      ["twitter:card"], ["twitter:title"], ["twitter:description"], ["twitter:image"]
    ];
    for (const [key, attr] of social) {
      if (!metaValue(html, key, attr || "name")) fail(page + ": missing " + key);
    }
    if (metaValue(html, "og:url", "property") !== canonical) {
      fail(page + ": og:url must match the canonical URL");
    }
    if (metaValue(html, "twitter:card") !== "summary_large_image") {
      fail(page + ": twitter:card must be summary_large_image");
    }
  }
}

let robots = "";
let sitemap = "";
let llms = "";
try { robots = await readFile(resolve(process.cwd(), "robots.txt"), "utf8"); }
catch { fail("robots.txt: file is missing"); }
try { sitemap = await readFile(resolve(process.cwd(), "sitemap.xml"), "utf8"); }
catch { fail("sitemap.xml: file is missing"); }
try { llms = await readFile(resolve(process.cwd(), "llms.txt"), "utf8"); }
catch { fail("llms.txt: file is missing"); }

if (robots && !robots.includes("Sitemap: " + ORIGIN + "/sitemap.xml")) {
  fail("robots.txt: sitemap directive must use the Cloudflare production origin");
}
if (robots && /aaramora-platform\.vercel\.app/i.test(robots)) {
  fail("robots.txt: contains the retired Vercel host");
}

if (sitemap) {
  const actualUrls = [...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map(match => decodeEntities(match[1]));
  const expected = [...expectedIndexableUrls].sort();
  const actual = [...actualUrls].sort();
  if (actual.length !== expected.length || actual.some((url, index) => url !== expected[index])) {
    fail("sitemap.xml: URLs must exactly match the 16 canonical, indexable site pages; draft pages must stay excluded");
  }
  if (actualUrls.some(url => !url.startsWith(ORIGIN + "/"))) {
    fail("sitemap.xml: every URL must use the Cloudflare production origin");
  }
}

if (llms) {
  if (!/^# AARAMORA/m.test(llms)) fail("llms.txt: missing AARAMORA title");
  if (!/not a clinical service|not therapy|not diagnosis/i.test(llms)) {
    fail("llms.txt: must preserve the platform's non-clinical service boundary");
  }
  if (!/not a guarantee|does not guarantee|no guarantee/i.test(llms)) {
    fail("llms.txt: must not imply guaranteed search or AI inclusion");
  }
  const linkedUrls = [...llms.matchAll(/\]\((https:\/\/[^)]+)\)/g)].map(match => match[1]);
  if (!linkedUrls.length) fail("llms.txt: expected links to canonical public pages");
  for (const url of linkedUrls) {
    if (!expectedIndexableUrls.includes(url)) fail("llms.txt: link is not an indexable canonical page: " + url);
  }
}

try {
  const home = await readFile(resolve(process.cwd(), "index.html"), "utf8");
  const scripts = [...home.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)];
  const jsonLdBlocks = scripts
    .filter(match => /application\/ld\+json/i.test(match[1]))
    .map(match => JSON.parse(match[2]));
  if (!jsonLdBlocks.length) {
    fail("index.html: missing JSON-LD structured data");
  } else {
    const nodes = jsonLdBlocks.flatMap(block => Array.isArray(block["@graph"]) ? block["@graph"] : [block]);
    const website = nodes.find(node => node["@type"] === "WebSite");
    const webpage = nodes.find(node => node["@type"] === "WebPage");
    if (!website) fail("index.html: JSON-LD must describe the WebSite");
    else {
      if (website.name !== "AARAMORA") fail("index.html: WebSite name must be AARAMORA");
      if (website.url !== ORIGIN + "/") fail("index.html: WebSite URL must match the canonical origin");
      if (website.inLanguage !== "en-IN") fail("index.html: WebSite language must be en-IN");
    }
    if (!webpage) fail("index.html: JSON-LD must describe the homepage as WebPage");
    else {
      if (webpage.url !== ORIGIN + "/") fail("index.html: WebPage URL must match the homepage canonical");
      if (webpage.isPartOf?.["@id"] !== ORIGIN + "/#website") {
        fail("index.html: WebPage must reference the declared WebSite");
      }
    }
  }
} catch (error) {
  fail("index.html: JSON-LD could not be parsed (" + error.message + ")");
}

if (failures.length) {
  console.error("AARAMORA discoverability checks failed:");
  for (const failure of failures) console.error("- " + failure);
  process.exitCode = 1;
} else {
  console.log(
    "AARAMORA discoverability checks passed: " + PAGES.length +
    " pages, " + expectedIndexableUrls.length +
    " indexable URLs, 3 noindex drafts, unique metadata, social cards, sitemap, JSON-LD and llms.txt."
  );
}
