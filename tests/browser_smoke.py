"""Real-browser responsive and interaction checks for AARAMORA.

Run in CI after installing Playwright and its Chromium browser:
    python tests/browser_smoke.py

The server is local-only. External requests are blocked so the smoke test stays
deterministic and verifies that all required behavior works without a third-party
widget, chat runtime, analytics service, or remote JavaScript.
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os
import threading
import unittest

from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parents[1]
BASE_HOST = "127.0.0.1"
ARTIFACT_DIR = Path(os.environ.get("AARAMORA_ARTIFACT_DIR", "/tmp/aaramora-browser-qa"))


class QuietRequestHandler(SimpleHTTPRequestHandler):
    def log_message(self, format_string, *args):
        # Keep CI logs focused on assertions rather than every static asset.
        return


class AaramoraBrowserSmoke(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(
            (BASE_HOST, 0),
            partial(QuietRequestHandler, directory=str(ROOT)),
        )
        cls.port = cls.server.server_address[1]
        cls.base_url = f"http://{BASE_HOST}:{cls.port}"
        cls.server_thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.server_thread.start()
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch(headless=True)
        ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)

    @classmethod
    def tearDownClass(cls):
        if hasattr(cls, "browser"):
            cls.browser.close()
        if hasattr(cls, "playwright"):
            cls.playwright.stop()
        if hasattr(cls, "server"):
            cls.server.shutdown()
            cls.server.server_close()
            cls.server_thread.join(timeout=3)

    def open_page(self, path, width=1440, height=1000):
        context = self.browser.new_context(
            viewport={"width": width, "height": height},
            device_scale_factor=1,
            reduced_motion="reduce",
            service_workers="block",
        )

        def local_only(route):
            if route.request.url.startswith(self.base_url):
                route.continue_()
            else:
                route.abort()

        context.route("**/*", local_only)
        page = context.new_page()
        page.set_default_timeout(6000)
        page_errors = []
        post_requests = []
        page.on("pageerror", lambda error: page_errors.append(str(error)))
        page.on(
            "request",
            lambda request: post_requests.append(request.url)
            if request.method not in ("GET", "HEAD")
            else None,
        )
        response = page.goto(f"{self.base_url}/{path}", wait_until="domcontentloaded")
        self.assertIsNotNone(response, f"No response while loading {path}")
        self.assertEqual(response.status, 200, f"Unexpected status while loading {path}")
        return context, page, page_errors, post_requests

    def assert_no_horizontal_overflow(self, page, label):
        metrics = page.evaluate(
            """() => ({
              viewport: document.documentElement.clientWidth,
              document: document.documentElement.scrollWidth,
              body: document.body.scrollWidth
            })"""
        )
        self.assertLessEqual(
            metrics["document"],
            metrics["viewport"] + 1,
            f"{label} has horizontal document overflow: {metrics}",
        )
        self.assertLessEqual(
            metrics["body"],
            metrics["viewport"] + 1,
            f"{label} has horizontal body overflow: {metrics}",
        )

    def assert_fixed_controls_are_owned_by_the_site(self, page):
        fixed_classes = page.evaluate(
            """() => Array.from(document.querySelectorAll("body *"))
              .filter((element) => getComputedStyle(element).position === "fixed")
              .map((element) => {
                const classes = typeof element.className === "string"
                  ? element.className.trim().split(/\\s+/).filter(Boolean)
                  : [];
                return element.id || classes.join(".") || element.tagName.toLowerCase();
              })"""
        )
        allowed_controls = {"help-pill", "tonight-floating", "tonight-toggle"}
        unexpected = set(fixed_classes) - allowed_controls
        self.assertEqual(
            unexpected,
            set(),
            f"Unexpected fixed-position element found: {fixed_classes}",
        )
        self.assertIn("tonight-toggle", fixed_classes, "The Tonight mode control must remain available")
        self.assertEqual(page.locator("iframe").count(), 0, "Unexpected iframe/widget")
        self.assertEqual(
            page.locator('script[src^="http"]').count(),
            0,
            "A remote JavaScript runtime is not permitted",
        )

    def screenshot(self, page, filename):
        page.screenshot(path=str(ARTIFACT_DIR / filename), full_page=True, animations="disabled")

    def run_axe(self, page, label):
        axe_path = Path(os.environ.get("AXE_CORE_JS", ""))
        self.assertTrue(axe_path.is_file(), "AXE_CORE_JS must point to the pinned local axe-core file")
        page.add_script_tag(path=str(axe_path))
        results = page.evaluate(
            """async () => await axe.run(document, {
              runOnly: {
                type: "tag",
                values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
              }
            })"""
        )
        violations = [
            {
                "id": item["id"],
                "impact": item.get("impact"),
                "help": item["help"],
                "nodes": [
                    {"target": node["target"], "summary": node["failureSummary"]}
                    for node in item.get("nodes", [])
                ],
            }
            for item in results["violations"]
        ]
        self.assertEqual(violations, [], f"axe accessibility violations on {label}: {violations}")

    def test_quiet_space_desktop_game_reflection_privacy_and_tonight_mode(self):
        context, page, page_errors, post_requests = self.open_page("quiet-space.html")
        try:
            self.assertEqual(page.locator("h1").inner_text(), "A little room to pause.")
            page.locator("#puzzle-grid .qs-letter").first.wait_for(state="visible")
            self.assertEqual(page.locator("#puzzle-grid .qs-letter").count(), 25)
            target = page.locator("#puzzle-target-word").inner_text()
            self.assertRegex(target, r"^[A-Z]{5}$")
            self.assertIn("Sound is off", page.locator("#sound-status").inner_text())
            self.assertTrue(page.locator("#reflection-support-note").is_visible())
            self.assert_no_horizontal_overflow(page, "Quiet Space desktop")
            self.assert_fixed_controls_are_owned_by_the_site(page)
            self.run_axe(page, "Quiet Space day mode")
            self.screenshot(page, "quiet-space-desktop-day.png")

            # New puzzle must choose a different word; Reset clears the selection only.
            page.locator("#puzzle-new").click()
            next_target = page.locator("#puzzle-target-word").inner_text()
            self.assertNotEqual(target, next_target)
            page.locator("#puzzle-grid .qs-letter").first.click()
            self.assertEqual(page.locator('#puzzle-grid [aria-pressed="true"]').count(), 1)
            page.locator("#puzzle-reset").click()
            self.assertEqual(page.locator('#puzzle-grid [aria-pressed="true"]').count(), 0)
            self.assertEqual(page.locator("#puzzle-target-word").inner_text(), next_target)

            # Hint and reveal expose state accessibly; selecting after reveal clears its path.
            page.locator("#puzzle-hint").click()
            self.assertTrue(page.locator("#puzzle-hint-text").is_visible())
            self.assertEqual(page.locator("#puzzle-hint").get_attribute("aria-expanded"), "true")
            page.locator("#puzzle-hint").click()
            self.assertFalse(page.locator("#puzzle-hint-text").is_visible())
            page.locator("#puzzle-reveal").click()
            self.assertEqual(page.locator('#puzzle-grid [aria-pressed="true"]').count(), 5)
            page.locator("#puzzle-grid .qs-letter").first.click()
            self.assertEqual(page.locator('#puzzle-grid [aria-pressed="true"]').count(), 1)
            page.locator("#puzzle-reset").click()

            # Four demo-only notes stay on this page and remain editable until cleared.
            answers = [
                "Synthetic browser QA note one.",
                "Synthetic browser QA note two.",
                "Synthetic browser QA note three.",
                "Synthetic browser QA note four.",
            ]
            for index, answer in enumerate(answers, start=1):
                field = page.locator(f"#reflection-answer-{index}")
                field.fill(answer)
                if index < 4:
                    page.locator("#reflection-next").click()
                    self.assertTrue(page.locator(f'[data-reflection-step]:nth-child({index + 1})').is_visible())

            self.assertEqual(page.locator("#reflection-progress-label").inner_text(), "Step 4 of 4")
            self.assertEqual(page.locator("#reflection-progress-fill").evaluate("(el) => el.style.width"), "100%")
            page.locator("#reflection-next").click()
            self.assertTrue(page.locator("#reflection-review").is_visible())
            self.assertTrue(page.locator("#reflection-support-note").is_visible())
            self.assertEqual(page.locator(".qs-summary-item").count(), 4)
            page.locator(".qs-summary-edit").first.click()
            self.assertTrue(page.locator('[data-reflection-step]:nth-child(1)').is_visible())
            self.assertEqual(page.locator("#reflection-answer-1").input_value(), answers[0])

            # Return to review, clear, and verify no note survives a reload.
            for _ in range(3):
                page.locator("#reflection-next").click()
            page.locator("#reflection-next").click()
            self.assertTrue(page.locator("#reflection-review").is_visible())
            page.locator("#reflection-clear-review").click()
            self.assertTrue(page.locator('[data-reflection-step]:nth-child(1)').is_visible())
            for index in range(1, 5):
                self.assertEqual(page.locator(f"#reflection-answer-{index}").input_value(), "")
            page.reload(wait_until="domcontentloaded")
            page.locator("#puzzle-grid .qs-letter").first.wait_for(state="visible")
            for answer in answers:
                self.assertNotIn(answer, page.locator("body").inner_text())

            # Tone switch and reduced-motion preference both work in a clean context.
            page.locator("#tonight-toggle").click()
            self.assertEqual(page.locator("body").get_attribute("data-theme"), "tonight")
            self.assertTrue(page.locator("#tonight-toggle").get_attribute("aria-pressed") == "true")
            self.assertEqual(page.evaluate("matchMedia('(prefers-reduced-motion: reduce)').matches"), True)
            self.assertEqual(page.evaluate("getComputedStyle(document.documentElement).scrollBehavior"), "auto")
            self.assert_no_horizontal_overflow(page, "Quiet Space Tonight")
            self.run_axe(page, "Quiet Space Tonight mode")
            self.screenshot(page, "quiet-space-desktop-tonight.png")

            self.assertEqual(post_requests, [], "The static pages must not POST visitor content")
            self.assertEqual(page_errors, [], f"Browser JavaScript errors: {page_errors}")
        finally:
            context.close()

    def test_quiet_space_mobile_390_and_360(self):
        for width, expected_action_columns in ((390, 2), (360, 1)):
            with self.subTest(width=width):
                context, page, page_errors, post_requests = self.open_page(
                    "quiet-space.html", width=width, height=844
                )
                try:
                    page.locator("#puzzle-grid .qs-letter").first.wait_for(state="visible")
                    self.assert_no_horizontal_overflow(page, f"Quiet Space {width}px")
                    columns = page.locator(".qs-puzzle-actions").evaluate(
                        "(el) => getComputedStyle(el).gridTemplateColumns.split(' ').length"
                    )
                    self.assertEqual(columns, expected_action_columns)
                    self.assertEqual(page.locator("#puzzle-grid .qs-letter").count(), 25)
                    self.assertTrue(page.locator(".menu-toggle").is_visible())
                    self.assertTrue(page.locator(".help-pill").is_visible())
                    self.assertTrue(page.locator("#tonight-toggle").is_visible())

                    # Every fixed action must fit inside the visible viewport.
                    for selector in (".help-pill", "#tonight-toggle", ".quick-exit", ".menu-toggle"):
                        box = page.locator(selector).first.bounding_box()
                        self.assertIsNotNone(box, f"{selector} has no layout box")
                        self.assertGreaterEqual(box["x"], -1, f"{selector} clipped on the left at {width}px")
                        self.assertLessEqual(box["x"] + box["width"], width + 1, f"{selector} clipped on the right at {width}px")

                    self.assertEqual(
                        page.locator(".help-pill").evaluate("(el) => getComputedStyle(el).position"),
                        "fixed",
                        "The mobile Get help control should stay available",
                    )

                    # Check the skip link is the first keyboard stop and has a visible focus ring.
                    page.keyboard.press("Tab")
                    focused_class = page.evaluate("document.activeElement.className")
                    self.assertIn("skip-link", focused_class)
                    focus_outline = page.evaluate("getComputedStyle(document.activeElement).outlineWidth")
                    self.assertEqual(focus_outline, "3px")

                    page.locator(".menu-toggle").click()
                    self.assertEqual(page.locator(".menu-toggle").get_attribute("aria-expanded"), "true")
                    self.assertTrue(page.locator(".main-nav.open").is_visible())
                    page.locator(".menu-toggle").click()
                    self.assertEqual(page.locator(".menu-toggle").get_attribute("aria-expanded"), "false")
                    self.screenshot(page, f"quiet-space-mobile-{width}.png")
                    self.assertEqual(page_errors, [], f"Browser JavaScript errors: {page_errors}")
                    self.assertEqual(post_requests, [])
                finally:
                    context.close()

    def test_gentle_activities_homepage_and_tonight_mode_at_mobile_sizes(self):
        for width in (390, 360):
            with self.subTest(page="gentle-activities", width=width):
                context, page, page_errors, post_requests = self.open_page(
                    "gentle-activities.html", width=width, height=844
                )
                try:
                    self.assertEqual(page.locator(".activity-card").count(), 4)
                    self.assertEqual(page.locator(".gentle-destination-card").count(), 2)
                    self.assertTrue(page.locator(".gentle-help-panel").is_visible())
                    self.assert_no_horizontal_overflow(page, f"Gentle Activities {width}px")
                    self.run_axe(page, f"Gentle Activities day {width}px")
                    page.locator("#tonight-toggle").click()
                    self.assertEqual(page.locator("body").get_attribute("data-theme"), "tonight")
                    self.assert_no_horizontal_overflow(page, f"Gentle Activities Tonight {width}px")
                    self.run_axe(page, f"Gentle Activities Tonight {width}px")
                    self.screenshot(page, f"gentle-activities-mobile-{width}-tonight.png")
                    self.assertEqual(page_errors, [], f"Browser JavaScript errors: {page_errors}")
                    self.assertEqual(post_requests, [])
                finally:
                    context.close()

        context, page, page_errors, post_requests = self.open_page("index.html", width=390, height=844)
        try:
            self.assertTrue(page.locator("#home-title").is_visible())
            self.assertEqual(page.locator(".pathway").count(), 3)
            self.assert_no_horizontal_overflow(page, "AARAMORA homepage mobile")
            self.run_axe(page, "AARAMORA homepage mobile")
            self.screenshot(page, "homepage-mobile-390.png")
            page.locator("#tonight-toggle").click()
            self.assertEqual(page.locator("body").get_attribute("data-theme"), "tonight")
            self.run_axe(page, "AARAMORA homepage Tonight mode mobile")
            self.screenshot(page, "homepage-mobile-390-tonight.png")
            self.assertEqual(page_errors, [], f"Browser JavaScript errors: {page_errors}")
            self.assertEqual(post_requests, [])
        finally:
            context.close()

    def test_clean_browser_has_only_the_two_documented_fixed_actions(self):
        for path in ("index.html", "quiet-space.html", "gentle-activities.html"):
            context, page, page_errors, post_requests = self.open_page(path, width=390, height=844)
            try:
                self.assert_fixed_controls_are_owned_by_the_site(page)
                self.assert_no_horizontal_overflow(page, path)
                self.assertEqual(page_errors, [], f"Browser JavaScript errors on {path}: {page_errors}")
                self.assertEqual(post_requests, [])
            finally:
                context.close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
