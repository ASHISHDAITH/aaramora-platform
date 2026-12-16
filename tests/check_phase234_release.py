"""Regression checks for AARAMORA Phases 2–4 shared-shell and long-page work."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parents[1]
HTML_FILES = sorted(ROOT.glob("*.html"))


def human_date(iso: str) -> str:
    value = date.fromisoformat(iso)
    return f"{value.day} {value.strftime('%B %Y')}"


class SharedShellTests(unittest.TestCase):
    def test_all_root_pages_keep_shared_support_and_navigation(self):
        self.assertGreaterEqual(len(HTML_FILES), 21)
        for path in HTML_FILES:
            html = path.read_text(encoding="utf-8")
            with self.subTest(page=path.name):
                self.assertIn('class="support-ribbon"', html)
                self.assertIn('class="site-header"', html)
                self.assertIn('class="main-nav"', html)
                self.assertIn('class="quick-exit"', html)
                self.assertIn('href="tel:14416"', html)
                self.assertIn('href="tel:112"', html)
                self.assertEqual(html.count('id="tonight-toggle"'), 1)
                self.assertIn('class="theme-toggle"', html)
                self.assertIn('href="/assets/css/sitewide-enhancements.css"', html)
                self.assertIn('<script src="/site.js" defer></script>', html)
                self.assertRegex(html, r"<footer\b")
                self.assertLess(html.index('class="support-ribbon"'), html.index('class="site-header"'))

    def test_service_dates_match_central_register(self):
        register = json.loads((ROOT / "data/service-links.json").read_text(encoding="utf-8"))
        records = {item["id"]: item for item in register["records"]}
        tele = human_date(records["tele-manas"]["lastVerified"])
        emergency = human_date(records["erss-112"]["lastVerified"])
        for path in HTML_FILES:
            html = path.read_text(encoding="utf-8")
            with self.subTest(page=path.name):
                self.assertIn(f"Source checked {tele}", html)
                self.assertIn(f"Source checked {emergency}", html)
        build = (ROOT / "scripts/build-static-site.sh").read_text(encoding="utf-8")
        self.assertIn("sync-service-dates.mjs", build)
        sync = (ROOT / "scripts/sync-service-dates.mjs").read_text(encoding="utf-8")
        self.assertIn("service-links.json", sync)
        self.assertIn("lastVerified", sync)


    def test_build_date_sync_uses_the_central_register(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            (output / "data").mkdir()
            shutil.copyfile(ROOT / "data/service-links.json", output / "data/service-links.json")
            sample = output / "sample.html"
            sample.write_text(
                '<div class="support-ribbon"><a>Tele-MANAS 14416</a><small>Source checked 13 December 2026</small>'
                '<a>Emergency 112</a><small>Source checked 24 November 2026</small></div>',
                encoding="utf-8",
            )
            result = subprocess.run(
                ["node", str(ROOT / "scripts/sync-service-dates.mjs"), str(output)],
                check=True, capture_output=True, text=True,
            )
            rendered = sample.read_text(encoding="utf-8")
            self.assertIn("Source checked 16 December 2026", rendered)
            self.assertIn("Source checked 24 November 2026", rendered)
            self.assertIn("Tele-MANAS 16 December 2026", result.stdout)

    def test_womens_health_and_yoga_have_linked_topic_indexes(self):
        women = (ROOT / "womens-health.html").read_text(encoding="utf-8")
        yoga = (ROOT / "yoga-and-breath.html").read_text(encoding="utf-8")
        for target in ("pmos", "endometriosis", "heavy-periods", "pms-pmdd", "menopause", "thyroid", "iron-deficiency", "postpartum", "appointment-prep"):
            self.assertIn(f'href="#{target}"', women)
            self.assertIn(f'id="{target}"', women)
        self.assertIn('name="robots" content="noindex', women)
        self.assertIn("top-postpartum-warning", women)
        for target in ("safety", "practices", "evidence", "yoga-review-status"):
            self.assertIn(f'href="#{target}"', yoga)
            self.assertIn(f'id="{target}"', yoga)

    def test_theme_control_is_in_navigation_not_fixed_over_page_content(self):
        for path in HTML_FILES:
            html = path.read_text(encoding="utf-8")
            with self.subTest(page=path.name):
                nav_start = html.index('<nav class="main-nav"')
                nav_end = html.index("</nav>", nav_start)
                button = html.index('id="tonight-toggle"')
                self.assertGreater(button, nav_start)
                self.assertLess(button, nav_end)
                self.assertNotIn('class="tonight-floating"', html)


class LongPageIndexTests(unittest.TestCase):
    def test_understand_index_targets_existing_guides(self):
        html = (ROOT / "wellbeing.html").read_text(encoding="utf-8")
        start = html.index('aria-label="Understand topics"')
        end = html.index("</nav>", start)
        targets = re.findall(r'<a href="#([^"]+)">', html[start:end])
        for target in targets:
            self.assertRegex(html, rf'\bid="{re.escape(target)}"')

    def test_check_ins_index_targets_all_four_tools(self):
        html = (ROOT / "check-ins.html").read_text(encoding="utf-8")
        self.assertIn('aria-label="Check-in tools"', html)
        for target in ("guide-finder", "problem-bench", "womens-health-planner", "cycle-log"):
            self.assertIn(f'href="#{target}"', html)
            self.assertIn(f'id="{target}"', html)

    def test_relationship_deep_links_preserve_safety_first(self):
        html = (ROOT / "relationships.html").read_text(encoding="utf-8")
        start = html.index('aria-label="Relationship Corner pathways"')
        end = html.index("</nav>", start)
        first_nav = html[start:end]
        self.assertLess(first_nav.index('href="#safety"'), first_nav.index('href="/relationship-glossary'))
        self.assertIn('class="relationship-section-index"', html)
        for target in ("relationship-problems", "india-love-marriage-guide", "relationship-foundations", "relationship-age-stages"):
            self.assertIn(f'href="#{target}"', html)
            self.assertIn(f'id="{target}"', html)

    def test_existing_library_and_glossary_disclosure_systems_remain(self):
        library = (ROOT / "reading-library.html").read_text(encoding="utf-8")
        glossary = (ROOT / "relationship-glossary.html").read_text(encoding="utf-8")
        self.assertIn('id="browse-shelves"', library)
        self.assertIn('id="catalogue-results"', library)
        self.assertGreaterEqual(len(re.findall(r'<details\b', glossary)), 40)
        self.assertIn('id="concept-library"', glossary)


if __name__ == "__main__":
    unittest.main()
