#!/usr/bin/env python3
"""Static regression checks for AARAMORA Phase 1 contrast and overflow fixes."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def contrast_ratio(foreground: str, background: str) -> float:
    def luminance(value: str) -> float:
        channels = [int(value[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
        return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]
    a, b = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (a + 0.05) / (b + 0.05)


class PhaseOneVisualRegressionTests(unittest.TestCase):
    def test_reading_library_hero_uses_high_contrast_on_dark_tokens(self):
        css = (ROOT / "assets/css/reading-library.css").read_text(encoding="utf-8")
        self.assertIn("--on-dark:#F6F0E1", css)
        self.assertIn("--on-dark-muted:#D7D0BE", css)
        self.assertIn("color:var(--on-dark)", css)
        self.assertIn("color:var(--on-dark-muted)", css)
        self.assertIn("color:#F0B39A", css)
        for background in ("#0B1B24", "#0D2B3E", "#25483A"):
            for foreground in ("#F6F0E1", "#D7D0BE", "#F0B39A"):
                self.assertGreaterEqual(contrast_ratio(foreground, background), 4.5, f"{foreground} on {background}")

    def test_review_note_is_light_with_dark_text_in_both_themes(self):
        css = (ROOT / "assets/css/reading-library.css").read_text(encoding="utf-8")
        self.assertIn("background:#F6F0E1", css)
        self.assertIn("color:#253A30", css)
        self.assertIn("body.reading-library-page[data-theme=\"tonight\"] .hero .review-note p", css)
        self.assertIn("body.reading-library-page[data-theme=\"tonight\"] .hero .review-note a", css)
        self.assertGreaterEqual(contrast_ratio("#253A30", "#F6F0E1"), 4.5)

    def test_about_attribution_can_wrap(self):
        page = (ROOT / "about.html").read_text(encoding="utf-8")
        css = (ROOT / "site.css").read_text(encoding="utf-8")
        self.assertIn('<body class="about-page">', page)
        self.assertIn(".about-page .content-panel strong", css)
        self.assertIn("overflow-wrap:anywhere", css)

    def test_trust_table_is_contained_and_keyboard_reachable(self):
        page = (ROOT / "trust.html").read_text(encoding="utf-8")
        css = (ROOT / "site.css").read_text(encoding="utf-8")
        self.assertRegex(page, r'<div class="table-scroll"[^>]*role="region"[^>]*tabindex="0"')
        self.assertIn("min-width:0", css[css.index(".table-scroll{"):css.index(".table-scroll{") + 250])
        self.assertIn("overflow-x:auto", css[css.index(".table-scroll{"):css.index(".table-scroll{") + 250])
        self.assertIn('class="project-lead-placeholder"', page)
        self.assertIn(".project-lead-placeholder{overflow-wrap:anywhere}", css)

    def test_service_worker_precache_has_no_duplicate_requests(self):
        source = (ROOT / "service-worker.js").read_text(encoding="utf-8")
        core = re.search(r"const CORE=\[(.*?)\];", source, re.S)
        self.assertIsNotNone(core)
        urls = re.findall(r'"([^"]+)"', core.group(1))
        self.assertEqual(len(urls), len(set(urls)))
        self.assertIn("Offline support could not be enabled.", (ROOT / "site.js").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
