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
    if ((attrs.rel || "").toLowerCase().split(/\s+/).includes(relation.toLowerCase())) return attrs.href || "";
  }
  return "";
}

function routeFor(page) {
  return page === "index.html" ? "/" : "/" + page.replace(/\.html$/i, "");
}

async function getText(path) {
  const url = new URL(path, ORIGIN);
  const response = await fetch(url, {
    redirect: "follow",
    headers: { "User-Agent": "AARAMORA-Discoverability-Audit/1.0", "Accept": "text/html,application/xml,text/plain,*/*" },
    signal: AbortSignal.timeout(20000)
  });
  if (!response.ok) {
    throw new Error(path + " returned HTTP " + response.status);
  }
  return { body: await response.text(), contentType: response.headers.get("content-type") || "", finalUrl: response.url };
}

async function settle(path) {
  try {
    return { path, ...(await getText(path)) };
  } catch (error) {
    failures.push(path + ": " + error.message);
    return { path, body: "", contentType: "", finalUrl: "" };
  }
}

const paths = [
  ...PAGES.map(page => routeFor(page)),
  "/robots.txt", "/sitemap.xml", "/llms.txt"
];
const responses = await Promise.all(paths.map(settle));
const byPath = new Map(responses.map(result => [result.path, result]));

const expectedIndexableUrls = [];
for (const page of PAGES) {
  const route = routeFor(page);
  const result = byPath.get(route);
  const html = result?.body || "";
  if (!html) continue;
  const expectedCanonical = ORIGIN + route;
  const title = decodeEntities((html.match(/<title\b[^>]*>([\s\S]*?)<\/title>/i) || [])[1] || "").trim();
  const description = metaValue(html, "description");
  const canonical = linkValue(html, "canonical");
  const isDraft = DRAFTS.has(page);

  if (!result.contentType.toLowerCase().includes("text/html")) {
    failures.push(route + ": expected HTML content type, got " + result.contentType);
  }
  if (!title) failures.push(route + ": missing title");
  if (description.length < 40 || description.length > 220) {
    failures.push(route + ": meta description length is " + description.length + " (expected 40–220)");
  }
  if (canonical !== expectedCanonical) {
    failures.push(route + ": canonical mismatch, found " + (canonical || "(missing)"));
  }

  if (isDraft) {
    if (!/noindex/i.test(metaValue(html, "robots"))) {
      failures.push(route + ": draft page is missing noindex");
    }
  } else {
    expectedIndexableUrls.push(expectedCanonical);
    const social = [
      ["og:type", "property"], ["og:title", "property"], ["og:description", "property"],
      ["og:url", "property"], ["og:image", "property"], ["twitter:card"],
      ["twitter:title"], ["twitter:description"], ["twitter:image"]
    ];
    for (const [key, attribute] of social) {
      if (!metaValue(html, key, attribute || "name")) failures.push(route + ": missing " + key);
    }
    if (metaValue(html, "og:url", "property") !== canonical) {
      failures.push(route + ": og:url does not match canonical");
    }
  }
}

const robots = byPath.get("/robots.txt")?.body || "";
if (!robots.includes("Sitemap: " + ORIGIN + "/sitemap.xml")) {
  failures.push("/robots.txt: sitemap directive missing or points to a different host");
}

const sitemap = byPath.get("/sitemap.xml")?.body || "";
const actualSitemapUrls = [...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map(match => decodeEntities(match[1]));
if (actualSitemapUrls.length !== expectedIndexableUrls.length ||
    [...actualSitemapUrls].sort().some((url, index) => url !== [...expectedIndexableUrls].sort()[index])) {
  failures.push("/sitemap.xml: entries do not exactly match public canonical pages");
}

const llms = byPath.get("/llms.txt")?.body || "";
if (!/^# AARAMORA/m.test(llms)) failures.push("/llms.txt: missing AARAMORA heading");
if (!/not therapy|not diagnosis|not a clinical service/i.test(llms)) {
  failures.push("/llms.txt: missing non-clinical service boundary");
}
if (!/does not guarantee|no guarantee|not guaranteed/i.test(llms)) {
  failures.push("/llms.txt: missing no-guarantee statement");
}
const llmsLinks = [...llms.matchAll(/\]\((https:\/\/[^)]+)\)/g)].map(match => match[1]);
if (!llmsLinks.length) failures.push("/llms.txt: no canonical page links found");
for (const url of llmsLinks) {
  if (!expectedIndexableUrls.includes(url)) failures.push("/llms.txt: non-canonical or non-indexable URL " + url);
}

const home = byPath.get("/")?.body || "";
const ldScripts = [...home.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)]
  .filter(match => /application\/ld\+json/i.test(match[1]));
let nodes = [];
for (const block of ldScripts) {
  try {
    const parsed = JSON.parse(block[2]);
    nodes.push(...(Array.isArray(parsed["@graph"]) ? parsed["@graph"] : [parsed]));
  } catch (error) {
    failures.push("/: invalid JSON-LD (" + error.message + ")");
  }
}
if (!nodes.some(node => node["@type"] === "WebSite")) failures.push("/: WebSite JSON-LD missing");
if (!nodes.some(node => node["@type"] === "WebPage")) failures.push("/: WebPage JSON-LD missing");

if (failures.length) {
  console.error("AARAMORA live discoverability audit failed:");
  for (const failure of failures) console.error("- " + failure);
  process.exitCode = 1;
} else {
  console.log(
    "AARAMORA live discoverability audit passed: " + PAGES.length +
    " routes returned HTML 200; " + expectedIndexableUrls.length +
    " indexable pages, " + DRAFTS.size +
    " noindex drafts, sitemap, robots, JSON-LD and llms.txt verified."
  );
}
