import { readFile } from "node:fs/promises";
import { resolve } from "node:path";

const pages = [
  "index.html", "get-help.html", "wellbeing.html", "tools.html",
  "check-ins.html", "relationships.html", "reading-library.html", "faith-and-wisdom.html",
  "yoga-and-breath.html", "gentle-activities.html", "access-map.html",
  "trust.html", "privacy.html", "about.html"
];
const guidePages = new Set([
  "wellbeing.html", "relationships.html", "yoga-and-breath.html",
  "gentle-activities.html"
]);
const bannedPhrases = [
  "repository", "uploaded research report", "rubric was not found",
  "later build", "ai research corpus", "todo in visible text"
];
const failures = [];

for (const page of pages) {
  let html;
  try {
    html = await readFile(resolve(process.cwd(), page), "utf8");
  } catch {
    failures.push(`${page}: file is missing`);
    continue;
  }
  const lower = html.toLowerCase();
  const count = lower.split("<h1").length - 1;
  const checks = [
    [lower.includes("<title>") && lower.includes("</title>"), "missing page title"],
    [lower.includes('rel="canonical"') && lower.includes("https://aaramora-platform.vercel.app"), "missing canonical URL"],
    [lower.includes('class="support-ribbon"') || (lower.includes("tel:14416") && lower.includes("tel:112")), "missing crisis/support contacts"],
    [lower.includes('href="#main-content"') && lower.includes('id="main-content"'), "missing skip link or main landmark"],
    [count === 1, "expected exactly one H1"],
    [!bannedPhrases.some(phrase => lower.includes(phrase)), "contains a public developer/process phrase from the cleanup list"],
    [!lower.includes('href="mailto:"') && !lower.includes('href="mailto:?'), "contains an empty mailto link"]
  ];
  for (const [passed, reason] of checks) if (!passed) failures.push(`${page}: ${reason}`);
  if (guidePages.has(page) && !lower.includes("guide-review-note") && !lower.includes("concept-review-note")) {
    failures.push(`${page}: missing visible author/review note`);
  }
}
if (failures.length) {
  console.error("AARAMORA site checks failed:");
  for (const failure of failures) console.error(`- ${failure}`);
  process.exitCode = 1;
} else {
  console.log(`AARAMORA site checks passed for ${pages.length} pages.`);
}
