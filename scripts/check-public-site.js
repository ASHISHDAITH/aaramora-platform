"use strict";
const fs = require("node:fs");
const path = require("node:path");
const root = process.cwd();
const pages = [
 "index.html","get-help.html","about.html","access-map.html","check-ins.html",
 "community.html","gentle-activities.html","offline.html","privacy.html",
 "reading-library.html","faith-and-wisdom.html","relationships.html","relationship-reflections.html","relationship-glossary.html","research.html","tools.html",
 "trust.html","wellbeing.html","womens-health.html","yoga-and-breath.html","404.html"
];
const guidePages = [
 "wellbeing.html","tools.html","check-ins.html","relationships.html","relationship-reflections.html","relationship-glossary.html",
 "reading-library.html","yoga-and-breath.html","gentle-activities.html",
 "access-map.html","womens-health.html","research.html"
];
const banned = [
 /\brepository\b/i, /uploaded research report/i, /\brubric\b/i,
 /later build/i, /\bcorpus\b/i, /\bmanifest\b/i, /\bTODO\b/i
];
let failed = 0;
function fail(message) { console.error("FAIL", message); failed += 1; }
for (const file of pages) {
 const target = path.join(root, file);
 if (!fs.existsSync(target)) { fail(file + " is missing"); continue; }
 const html = fs.readFileSync(target, "utf8");
 if (!/<title\b[^>]*>[^<]+<\/title>/i.test(html)) fail(file + " has no title");
 if (!/<link\b[^>]*rel=["']canonical["'][^>]*>/i.test(html)) fail(file + " has no canonical");
 if (!/class=["'][^"']*\bsupport-ribbon\b/i.test(html)) fail(file + " has no support strip");
 if (!/class=["'][^"']*\bquick-exit\b/i.test(html)) fail(file + " has no Quick Exit");
 const visible = html
  .replace(/<!--[\s\S]*?-->/g, " ")
  .replace(/<script\b[\s\S]*?<\/script>/gi, " ")
  .replace(/<style\b[\s\S]*?<\/style>/gi, " ")
  .replace(/<[^>]+>/g, " ")
  .replace(/&(?:amp|lt|gt|quot|apos|nbsp);/g, " ")
  .replace(/\s+/g, " ");
 for (const pattern of banned) if (pattern.test(visible)) fail(file + " contains banned visible text: " + pattern);
}
for (const file of guidePages) {
 const html = fs.readFileSync(path.join(root, file), "utf8");
 if (!/class=["'][^"']*\breview-note\b/i.test(html)) fail(file + " has no review note");
}
for (const file of ["womens-health.html", "research.html", "community.html"]) {
 const html = fs.readFileSync(path.join(root, file), "utf8");
 if (!/name=["']robots["'][^>]*noindex/i.test(html)) fail(file + " must remain noindex");
}
if (failed) {
 console.error("\nSite checks failed: " + failed);
 process.exit(1);
}
console.log("AARAMORA public-site checks passed for " + pages.length + " pages.");
