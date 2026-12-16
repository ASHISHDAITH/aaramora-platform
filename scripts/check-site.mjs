import { readFile } from "node:fs/promises";
import { resolve } from "node:path";

const pages = [
  "index.html", "get-help.html", "wellbeing.html", "tools.html",
  "check-ins.html", "relationships.html", "relationship-reflections.html", "relationship-glossary.html", "reading-library.html", "faith-and-wisdom.html",
  "yoga-and-breath.html", "gentle-activities.html", "access-map.html",
  "trust.html", "privacy.html", "about.html",
  "womens-health.html", "research.html", "community.html"
];
const draftPages = new Set(["womens-health.html", "research.html", "community.html"]);
const guidePages = new Set(["wellbeing.html", "tools.html", "check-ins.html", "relationships.html", "relationship-reflections.html", "relationship-glossary.html", "reading-library.html", "yoga-and-breath.html", "gentle-activities.html", "access-map.html", "womens-health.html", "research.html"]);
const bannedPhrases = ["repository", "uploaded research report", "rubric was not found", "later build", "ai research corpus", "todo in visible text"];
const failures = [];

for (const page of pages) {
  let html;
  try { html = await readFile(resolve(process.cwd(), page), "utf8"); }
  catch { failures.push(page + ": file is missing"); continue; }
  const lower = html.toLowerCase();
  const count = lower.split("<h1").length - 1;
  const checks = [
    [lower.includes("<title>") && lower.includes("</title>"), "missing page title"],
    [lower.includes('rel="canonical"') && lower.includes("https://aaramora-platform.noa660219.workers.dev"), "missing Cloudflare canonical URL"],
    [!lower.includes("aaramora-platform.vercel.app"), "contains the retired Vercel canonical host"],
    [lower.includes('class="support-ribbon"') && lower.includes('href="tel:14416"') && lower.includes('href="tel:112"'), "missing crisis strip or tappable contact links"],
    [lower.includes('href="#main-content"') && lower.includes('id="main-content"'), "missing skip link or main landmark"],
    [count === 1, "expected exactly one H1"],
    [!bannedPhrases.some(phrase => lower.includes(phrase)), "contains a public developer/process phrase from the cleanup list"],
    [!lower.includes('href="mailto:"') && !lower.includes('href="mailto:?'), "contains an empty mailto link"]
  ];
  for (const [passed, reason] of checks) if (!passed) failures.push(page + ": " + reason);
  if (draftPages.has(page) && !lower.includes('name="robots" content="noindex,follow"')) failures.push(page + ": draft page must remain noindex");
  if (guidePages.has(page) && !lower.includes("review-note") && !lower.includes("guide-review-note") && !lower.includes("concept-review-note")) failures.push(page + ": missing visible author/review note");
}

for (const page of ["404.html", "offline.html"]) {
  let lower;
  try { lower = (await readFile(resolve(process.cwd(), page), "utf8")).toLowerCase(); }
  catch { failures.push(page + ": file is missing"); continue; }
  const checks = [
    [lower.includes("<title>") && lower.includes("</title>"), "missing page title"],
    [lower.includes('href="tel:14416"') && lower.includes('href="tel:112"'), "missing tappable crisis routes"],
    [lower.includes('href="#main-content"') && lower.includes('id="main-content"'), "missing skip link or main landmark"],
    [lower.split("<h1").length - 1 === 1, "expected exactly one H1"],
    [lower.includes('name="robots" content="noindex,follow"'), "utility/error page should be noindex"]
  ];
  for (const [passed, reason] of checks) if (!passed) failures.push(page + ": " + reason);
}

// The public robots and sitemap files must agree with the verified production origin.
const productionOrigin = "https://aaramora-platform.noa660219.workers.dev";
let robots;
let sitemap;
try { robots = await readFile(resolve(process.cwd(), "robots.txt"), "utf8"); }
catch { failures.push("robots.txt: file is missing"); }
try { sitemap = await readFile(resolve(process.cwd(), "sitemap.xml"), "utf8"); }
catch { failures.push("sitemap.xml: file is missing"); }

if (robots && !robots.includes("Sitemap: " + productionOrigin + "/sitemap.xml")) {
  failures.push("robots.txt: sitemap directive must use the Cloudflare production origin");
}
if (robots && robots.includes("aaramora-platform.vercel.app")) {
  failures.push("robots.txt: contains the retired Vercel host");
}
if (sitemap) {
  const sitemapUrls = [...sitemap.matchAll(/<loc>([^<]+)<\\/loc>/g)].map(match => match[1]);
  if (sitemapUrls.length !== 16) failures.push("sitemap.xml: expected 16 public indexable URLs");
  if (sitemapUrls.some(url => !url.startsWith(productionOrigin + "/"))) {
    failures.push("sitemap.xml: every URL must use the Cloudflare production origin");
  }
  if (sitemap.includes("aaramora-platform.vercel.app")) failures.push("sitemap.xml: contains the retired Vercel host");
}

if (failures.length) {
  console.error("AARAMORA site checks failed:");
  for (const failure of failures) console.error("- " + failure);
  process.exitCode = 1;
} else {
  console.log("AARAMORA site checks passed for " + pages.length + " main and draft pages, plus 404/offline utility pages.");
}