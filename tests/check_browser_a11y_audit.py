from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = (ROOT / "scripts" / "a11y-browser-audit.cjs").read_text(encoding="utf-8")
WORKFLOW = (ROOT / ".github" / "workflows" / "content-checks.yml").read_text(encoding="utf-8")
TOOLS_PAGE = (ROOT / "tools.html").read_text(encoding="utf-8")


class BrowserAccessibilityAuditChecks(unittest.TestCase):
    def test_audit_covers_all_primary_and_support_routes(self):
        for route in (
            '"/"',
            '"/get-help.html"',
            '"/wellbeing.html"',
            '"/tools.html"',
            '"/relationships.html"',
            '"/reading-library.html"',
            '"/trust.html"',
            '"/access-map.html"',
            '"/check-ins.html"',
            '"/gentle-activities.html"',
            '"/yoga-and-breath.html"',
            '"/womens-health.html"',
            '"/privacy.html"',
            '"/about.html"',
            '"/community.html"',
            '"/research.html"',
            '"/quiet-space.html"',
            '"/offline.html"',
        ):
            with self.subTest(route=route):
                self.assertIn(route, SCRIPT)

    def test_audit_checks_day_and_tonight_and_responsive_widths(self):
        for marker in (
            '"day"',
            '"tonight"',
            "1280, 768, 390, 360, 320",
            "wcag2a",
            "wcag21aa",
            "wcag22aa",
            "horizontal-overflow-",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, SCRIPT)

    def test_audit_checks_keyboard_navigation_and_page_landmarks(self):
        for marker in (
            "skipTargetExists",
            "mainCount",
            "duplicateIds",
            'page.keyboard.press("Escape")',
            'getAttribute("aria-expanded")',
            'document.activeElement?.matches(".menu-toggle")',
            'page.locator(".tonight-floating")',
            "reducedMotionScroll",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, SCRIPT)

    def test_key_user_interactions_are_exercised_in_the_browser_audit(self):
        for marker in (
            "format-filter-books", "catalogue-search-marathi", "catalogue-language-filter",
            "catalogue-clear-filters", "safety-form-support-output", "safety-form-reset",
            "safety-guide-route", "puzzle-new-word", "puzzle-hint",
            "puzzle-keyboard-selection", "puzzle-reveal-path", "puzzle-reset",
            "tonight-preference-persistence",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, SCRIPT)
        self.assertIn("Only the display preference is remembered", TOOLS_PAGE)
        self.assertNotIn("This changes only the current page and is not saved.", TOOLS_PAGE)

    def test_ci_installs_pinned_tools_and_runs_the_browser_audit(self):
        self.assertIn("playwright@1.66.0 axe-core@4.14.1", WORKFLOW)
        self.assertIn("npx playwright install --with-deps chromium", WORKFLOW)
        self.assertIn("node scripts/a11y-browser-audit.cjs", WORKFLOW)
        self.assertIn("actions/upload-artifact@v4", WORKFLOW)


if __name__ == "__main__":
    unittest.main()
