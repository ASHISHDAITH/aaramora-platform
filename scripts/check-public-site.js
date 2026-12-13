"use strict";
const fs = require("node:fs");
const path = require("node:path");
const root = process.cwd();
const pages = [
 "index.html","get-help.html","about.html","access-map.html","check-ins.html",
 "community.html","gentle-activities.html","offline.html","privacy.html",
 "reading-library.html","faith-and-wisdom.html","relationships.html",
 "relationship-reflections.html","relationship-glossary.html","research.html",
 "tools.html","trust.html","wellbeing.html","womens-health.html",
 "yoga-and-breath.html","404.html"
];
const guidePages = [
 "wellbeing.html","tools.html","check-ins.html","relationships.html",
 "relationship-reflections.html","relationship-glossary.html",
 "reading-library.html","yoga-and-breath.html","gentle-activities.html",
 "access-map.html","womens-health.html","research.html"
];
const bannedVisibleText = [
 /\brepository\b/i, /uploaded research report/i, /\brubric\b/i,
 /later build/i, /\bcorpus\b/i, /\bmanifest\b/i, /\bTODO\b/i,
 /\blast verified\b/i, /\b181\b/i
];
let failures = 0;
function fail(message) {
 console.error("FAIL", message);
 failures += 1;
}
for (const file of pages) {
 const target = path.join(root, file);
 if (!fs.existsSync(target)) {
  fail(file + " is missing");
  continue;
 }
 const html = fs.readFileSync(target, "utf8");
 if (!/<html\b[^>]*\blang=["'][^"']+["']/i.test(html)) fail(file + " has no document language");
 if (!/<title\b[^>]*>[^<]+<\/title>/i.test(html)) fail(file + " has no page title");
 if (!/<title\b[^>]*>[^<]*AARAMORA[^<]*<\/title>/i.test(html)) fail(file + " title must spell AARAMORA in uppercase");
 if (file !== "404.html" && !/<link\b[^>]*rel=["\x27]canonical["\x27][^>]*>/i.test(html)) fail(file + " has no canonical link");
 if (!/class=["'][^"']*\bsupport-ribbon\b/i.test(html)) fail(file + " has no crisis/support strip");
 if (!/href=["']tel:14416["']/i.test(html)) fail(file + " has no direct Tele-MANAS 14416 link");
 if (!/href=["']tel:112["']/i.test(html)) fail(file + " has no direct Emergency 112 link");
 if (!/class=["'][^"']*\bquick-exit\b/i.test(html)) fail(file + " has no Quick Exit");
 if (!/<header\b/i.test(html) || !/<footer\b/i.test(html)) fail(file + " must include header and footer landmarks");
 if (!/<main\b[^>]*id=["']main-content["']/i.test(html)) fail(file + " has no main landmark with the skip-link target");
 if ((html.match(/<h1\b/gi) || []).length !== 1) fail(file + " must have exactly one H1");
 for (const image of html.matchAll(/<img\b([^>]*)>/gi)) {
  const attrs = image[1];
  if (!/\balt=["'][^"']*["']/i.test(attrs)) fail(file + " has an image without alt text");
  if (!/\bwidth=["']\d+["']/i.test(attrs) || !/\bheight=["']\d+["']/i.test(attrs)) fail(file + " has an image without intrinsic dimensions");
 }
 for (const script of html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)) {
  if (!/\bsrc\s*=/.test(script[1]) && script[2].trim()) fail(file + " contains an inline script that conflicts with the first-party CSP");
 }
 const visible = html
  .replace(/<!--[\s\S]*?-->/g, " ")
  .replace(/<script\b[\s\S]*?<\/script>/gi, " ")
  .replace(/<style\b[\s\S]*?<\/style>/gi, " ")
  .replace(/<[^>]+>/g, " ")
  .replace(/&(?:amp|lt|gt|quot|apos|nbsp);/g, " ")
  .replace(/\s+/g, " ");
 for (const pattern of bannedVisibleText) {
  if (pattern.test(visible)) fail(file + " contains banned visible text: " + pattern);
 }
}
for (const file of guidePages) {
 const html = fs.readFileSync(path.join(root, file), "utf8");
 if (!/class=["'][^"']*\breview-note\b/i.test(html)) fail(file + " has no review note");
}
const sitemapPath = path.join(root, "sitemap.xml");
if (!fs.existsSync(sitemapPath)) {
 fail("sitemap.xml is missing");
} else {
 const sitemap = fs.readFileSync(sitemapPath, "utf8");
 for (const draft of ["womens-health", "research", "community"]) {
  if (sitemap.includes(draft)) fail("sitemap.xml includes draft page " + draft);
 }
}
for (const file of ["womens-health.html", "research.html", "community.html"]) {
 const html = fs.readFileSync(path.join(root, file), "utf8");
 if (!/name=["']robots["'][^>]*noindex/i.test(html)) fail(file + " must remain noindex");
}
if (failures) {
 console.error("\nSite checks failed: " + failures);
 process.exit(1);
}
console.log("AARAMORA public-site checks passed for " + pages.length + " pages.");
