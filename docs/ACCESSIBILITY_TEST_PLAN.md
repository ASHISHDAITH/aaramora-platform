# Accessibility test plan

Target: WCAG 2.2 AA. Automated checks are a starting point, not evidence of a completed accessibility audit.

## Browser matrix

Run all active pages at:
- 320 × 800, Day mode
- 320 × 800, Tonight mode
- 1280 × 900, Day mode
- 1280 × 900, Tonight mode

Check no horizontal clipping, 200% zoom reflow, skip link visibility, meaningful landmarks, one page-level H1, keyboard-only navigation, Escape-to-close menu, visible focus, sticky-header focus offset, 44 × 44 CSS pixel targets where practical, accordion/filter/timer/form keyboard use, live-region announcements, correct Hindi/Marathi language metadata, image dimensions and alternative text, accurate video captions, forced-colors mode, prefers-contrast and reduced motion.

## Playwright and axe outline

The repository does not currently include Playwright or axe. Add them as development-only dependencies only after approving that tooling change:

```sh
npm install --save-dev @playwright/test @axe-core/playwright
npx playwright install chromium
```

Example outline to adapt after the test harness is installed:

```js
import { test, expect } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";

const routes = ["/", "/get-help", "/wellbeing", "/tools", "/relationships",
  "/reading-library", "/yoga-and-breath", "/gentle-activities",
  "/access-map", "/trust", "/privacy"];
const sizes = [{ width: 320, height: 800 }, { width: 1280, height: 900 }];

for (const size of sizes) {
  for (const theme of ["day", "tonight"]) {
    for (const route of routes) {
      test("accessibility: " + route + " " + size.width + " " + theme, async ({ page }) => {
        await page.setViewportSize(size);
        await page.goto(route);
        if (theme === "tonight") await page.locator("#tonight-toggle").click();
        await expect(page.locator("main h1")).toHaveCount(1);
        const results = await new AxeBuilder({ page })
          .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"])
          .analyze();
        expect(results.violations).toEqual([]);
      });
    }
  }
}
```

Adapt the outline to the rendered page structure before treating it as runnable. Review axe findings manually. Automated checks cannot judge clinical accuracy, safety, correct focus order or whether language is understandable under distress.

Record browser, assistive technology, page, date, findings and retest results in the Trust Ledger. Keep clinical/safeguarding approval separate from accessibility approval.
