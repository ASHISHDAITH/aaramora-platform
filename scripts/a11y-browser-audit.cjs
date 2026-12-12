"use strict";

const fs = require("node:fs");
const { chromium } = require("playwright");
const axeSource = require("axe-core").source;

const BASE_URL = (process.env.AARAMORA_BASE_URL || "http://127.0.0.1:4173").replace(/\/+$/, "");
const REPORT_PATH = process.env.A11Y_REPORT_PATH || "/tmp/aaramora-browser-a11y.json";
const ROUTES = [
  "/",
  "/get-help.html",
  "/wellbeing.html",
  "/tools.html",
  "/relationships.html",
  "/reading-library.html",
  "/trust.html",
  "/access-map.html",
  "/check-ins.html",
  "/gentle-activities.html",
  "/yoga-and-breath.html",
  "/womens-health.html",
  "/privacy.html",
  "/about.html",
  "/community.html",
  "/research.html",
  "/quiet-space.html",
  "/offline.html"
];
const VIEWPORTS = [1280, 768, 390, 360, 320];
const WCAG_TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"];

const report = {
  baseUrl: BASE_URL,
  routes: [],
  axeScans: [],
  failures: [],
  responsiveWidths: VIEWPORTS,
  wcagTags: WCAG_TAGS,
  manualReviewRequired: [
    "NVDA, VoiceOver and TalkBack interaction and announcements",
    "Human 200% text resize and 400% browser zoom assessment",
    "Windows forced-colours/high-contrast review by an experienced evaluator",
    "Native-language pronunciation, cultural and clinical review"
  ]
};

function fail(route, check, detail) {
  report.failures.push({ route, check, detail: String(detail) });
}

async function scanAxe(page, route, theme) {
  const result = await page.evaluate(async (tags) => {
    return window.axe.run(document, {
      runOnly: { type: "tag", values: tags }
    });
  }, WCAG_TAGS);

  report.axeScans.push({
    route,
    theme,
    passes: result.passes.length,
    incomplete: result.incomplete.length,
    violations: result.violations.map((violation) => ({
      id: violation.id,
      impact: violation.impact,
      help: violation.help,
      helpUrl: violation.helpUrl,
      nodes: violation.nodes.map((node) => ({
        target: node.target,
        html: (node.html || "").slice(0, 900),
        summary: (node.failureSummary || "").slice(0, 900),
        checks: (node.any || []).map((check) => ({ id: check.id, message: check.message, data: check.data }))
      }))
    }))
  });

  for (const violation of result.violations) {
    fail(
      route,
      "axe:" + theme + ":" + violation.id,
      violation.impact + " - " + violation.help + " (" + violation.nodes.length + " affected node(s))"
    );
  }
}

async function auditRoute(browser, route) {
  const context = await browser.newContext({
    viewport: { width: 1280, height: 900 },
    reducedMotion: "reduce"
  });
  const page = await context.newPage();
  const pageErrors = [];
  const badResponses = [];

  page.on("pageerror", (error) => pageErrors.push(error.message));
  page.on("response", (response) => {
    const url = response.url();
    if (url.startsWith(BASE_URL) && response.status() >= 400) {
      badResponses.push(response.status() + " " + url);
    }
  });

  try {
    const response = await page.goto(BASE_URL + route, {
      waitUntil: "networkidle",
      timeout: 30000
    });
    if (!response || response.status() >= 400) {
      fail(route, "document-response", response ? response.status() : "No document response");
    }

    await page.addScriptTag({ content: axeSource });

    const pageShape = await page.evaluate(() => {
      const skip = document.querySelector(".skip-link");
      const skipTarget = skip && skip.getAttribute("href");
      const targetId = skipTarget && skipTarget.startsWith("#") ? skipTarget.slice(1) : "";
      return {
        title: document.title.trim(),
        language: document.documentElement.getAttribute("lang"),
        mainCount: document.querySelectorAll("main").length,
        h1Count: document.querySelectorAll("h1").length,
        skipPresent: Boolean(skip),
        skipTargetExists: Boolean(targetId && document.getElementById(targetId)),
        menuPresent: Boolean(document.querySelector(".menu-toggle")),
        themePresent: Boolean(document.querySelector("#tonight-toggle,[data-theme-toggle]")),
        duplicateIds: Array.from(document.querySelectorAll("[id]")).map((node)=>node.id).filter((id,index,ids)=>ids.indexOf(id)!==index),
        reducedMotionScroll: getComputedStyle(document.documentElement).scrollBehavior,
        scrollWidth: document.documentElement.scrollWidth,
        clientWidth: document.documentElement.clientWidth
      };
    });

    report.routes.push({ route, pageShape });

    if (!pageShape.title) fail(route, "document-title", "Missing or empty title");
    if (!pageShape.language) fail(route, "document-language", "Missing html lang attribute");
    if (pageShape.mainCount !== 1) fail(route, "main-landmark", "Expected exactly one main landmark; found " + pageShape.mainCount);
    if (pageShape.duplicateIds.length) fail(route, "duplicate-id", "Duplicate id values: " + [...new Set(pageShape.duplicateIds)].join(", "));
    if (!pageShape.h1Count) fail(route, "primary-heading", "No h1 heading found");
    if (!pageShape.skipPresent || !pageShape.skipTargetExists) {
      fail(route, "skip-link", "Skip link is missing or its fragment target does not exist");
    }
    if (pageShape.reducedMotionScroll !== "auto") {
      fail(route, "reduced-motion", "Expected scroll-behavior:auto; found " + pageShape.reducedMotionScroll);
    }

    await scanAxe(page, route, "day");

    // Exercise the shared mobile menu with one Escape key press and verify
    // that it closes and returns focus to its trigger.
    if (pageShape.menuPresent) {
      await page.setViewportSize({ width: 390, height: 844 });
      const menu = page.locator(".menu-toggle");
      await menu.click();
      const opened = await menu.getAttribute("aria-expanded");
      const navOpen = await page.locator(".main-nav").evaluate((node) => node.classList.contains("open"));
      if (opened !== "true" || !navOpen) {
        fail(route, "mobile-menu-open", "Menu did not expose its expanded state and open navigation");
      }
      await page.keyboard.press("Escape");
      const closed = await menu.getAttribute("aria-expanded");
      const focusReturned = await page.evaluate(() => document.activeElement?.matches(".menu-toggle") || false);
      if (closed !== "false" || !focusReturned) {
        fail(route, "mobile-menu-escape", "Escape did not close the menu and return focus to its trigger");
      }
    }

    // Check the page-specific responsive layouts at the widths in the manual
    // review plan. This is a geometric smoke check, not a visual judgement.
    for (const width of VIEWPORTS) {
      await page.setViewportSize({ width, height: 900 });
      const geometry = await page.evaluate(() => ({
        scrollWidth: document.documentElement.scrollWidth,
        clientWidth: document.documentElement.clientWidth
      }));
      if (geometry.scrollWidth > geometry.clientWidth + 1) {
        fail(
          route,
          "horizontal-overflow-" + width,
          "Document width " + geometry.scrollWidth + " exceeds viewport content width " + geometry.clientWidth
        );
      }
    }

    // The theme is a display-only preference. Verify the toggle changes the
    // body theme and accessible pressed state, then scan the dark surface.
    if (pageShape.themePresent) {
      await page.setViewportSize({ width: 1280, height: 900 });
      const themeButton = page.locator(".tonight-floating");
      await themeButton.click();
      const themeState = await page.evaluate(() => ({
        theme: document.body.dataset.theme,
        pressed: document.getElementById("tonight-toggle")?.getAttribute("aria-pressed")
      }));
      if (themeState.theme !== "tonight" || themeState.pressed !== "true") {
        fail(route, "tonight-toggle-on", JSON.stringify(themeState));
      } else {
        await scanAxe(page, route, "tonight");
      }

      await themeButton.click();
      const dayState = await page.evaluate(() => ({
        theme: document.body.dataset.theme,
        pressed: document.getElementById("tonight-toggle")?.getAttribute("aria-pressed")
      }));
      if (dayState.theme !== "day" || dayState.pressed !== "false") {
        fail(route, "tonight-toggle-off", JSON.stringify(dayState));
      }
    }

    for (const message of pageErrors) fail(route, "uncaught-page-error", message);
    for (const response of badResponses) fail(route, "same-origin-http-error", response);
  } catch (error) {
    fail(route, "browser-audit-exception", error.stack || error.message);
  } finally {
    await context.close();
  }
}

(async () => {
  const browser = await chromium.launch({ headless: true });
  try {
    for (const route of ROUTES) {
      process.stdout.write("Audit " + route + "\n");
      await auditRoute(browser, route);
    }
  } finally {
    await browser.close();
  }

  fs.writeFileSync(REPORT_PATH, JSON.stringify(report, null, 2), "utf8");

  const violationCount = report.axeScans.reduce((sum, scan) => sum + scan.violations.length, 0);
  const incompleteCount = report.axeScans.reduce((sum, scan) => sum + scan.incomplete, 0);

  console.log("");
  console.log("AARAMORA browser accessibility audit");
  console.log("Routes checked: " + report.routes.length);
  console.log("axe-core scans: " + report.axeScans.length);
  console.log("axe violations: " + violationCount);
  console.log("axe incomplete/manual review items: " + incompleteCount);
  console.log("Responsive widths checked: " + VIEWPORTS.join(", ") + " CSS px");
  console.log("Functional checks: skip links, main landmarks, reduced motion, mobile menu/Escape, Tonight mode");
  console.log("Report: " + REPORT_PATH);
  console.log("Manual screen-reader, native-language, forced-colours and human zoom testing remains required.");

  if (report.failures.length) {
    console.error("");
    console.error("Audit failures: " + report.failures.length);
    for (const item of report.failures) {
      console.error("- [" + item.route + "] " + item.check + ": " + item.detail);
    }
    process.exitCode = 1;
  } else {
    console.log("Browser audit passed.");
  }
})().catch((error) => {
  console.error(error.stack || error.message);
  process.exitCode = 1;
});
