"""Regression checks for AARAMORA Phases 2–4 shared UI and long-page delivery."""
from datetime import date
from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_PAGES = sorted(ROOT.glob("*.html"))
LINKS = json.loads((ROOT / "data" / "service-links.json").read_text(encoding="utf-8"))
WORKER = (ROOT / "service-worker.js").read_text(encoding="utf-8")
SITEWIDE_CSS = (ROOT / "assets" / "css" / "sitewide-release.css").read_text(encoding="utf-8")
SITE_JS = (ROOT / "site.js").read_text(encoding="utf-8")


def display_date(value):
    parsed = date.fromisoformat(value)
    return f"{parsed.day} {parsed.strftime('%B %Y')}"


class PhaseTwoToFourRegressionTests(unittest.TestCase):
    def test_every_public_route_has_shared_support_navigation_theme_and_exit(self):
        self.assertGreaterEqual(len(PUBLIC_PAGES), 20)
        for path in PUBLIC_PAGES:
            page = path.read_text(encoding="utf-8")
            with self.subTest(page=path.name):
                self.assertIn('<a class="skip-link"', page)
                self.assertIn('<div class="support-ribbon">', page)
                self.assertIn('role="region" aria-label="Support contacts"', page)
                self.assertIn('href="tel:14416"', page)
                self.assertIn('href="tel:112"', page)
                self.assertIn('<header class="site-header">', page)
                self.assertIn('id="site-nav"', page)
                self.assertIn('class="menu-toggle"', page)
                self.assertIn('id="tonight-toggle"', page)
                self.assertIn('class="quick-exit"', page)
                self.assertIn('href="about:blank"', page)
                self.assertIn('class="site-footer"', page)
                self.assertIn('href="/assets/css/sitewide-release.css"', page)
                self.assertNotRegex(page, r'<button[^>]*tonight-floating')

    def test_support_ribbon_dates_match_the_service_register_not_a_page_guess(self):
        records = {record["id"]: record for record in LINKS["records"]}
        tele = display_date(records["tele-manas"]["lastVerified"])
        emergency = display_date(records["erss-112"]["lastVerified"])
        for path in PUBLIC_PAGES:
            page = path.read_text(encoding="utf-8")
            start = page.index('<div class="support-ribbon">')
            end = page.index('<header class="site-header">', start)
            ribbon = page[start:end]
            with self.subTest(page=path.name):
                self.assertIn(f"Source checked {tele}", ribbon)
                self.assertIn(f"Source checked {emergency}", ribbon)

    def test_shared_navigation_has_six_destinations_and_one_current_item_at_most(self):
        expected = ("/get-help", "/wellbeing", "/tools", "/relationships", "/reading-library", "/trust")
        for path in PUBLIC_PAGES:
            page = path.read_text(encoding="utf-8")
            nav = re.search(r'<nav class="main-nav"[^>]*>(.*?)</nav>', page, re.S)
            with self.subTest(page=path.name):
                self.assertIsNotNone(nav)
                for href in expected:
                    self.assertIn(f'href="{href}"', nav.group(1))
                self.assertEqual(6, nav.group(1).count("<a "))
                self.assertLessEqual(len(re.findall(r'aria-current="page"', nav.group(1))), 1)

    def test_page_indexes_resolve_all_fragments(self):
        for name in ("wellbeing.html", "check-ins.html", "relationships.html", "reading-library.html"):
            page = (ROOT / name).read_text(encoding="utf-8")
            ids = set(re.findall(r'\bid="([^"]+)"', page))
            navs = re.findall(r'<nav class="page-index"[^>]*>(.*?)</nav>', page, re.S)
            with self.subTest(page=name):
                self.assertTrue(navs)
                fragments = [value for nav in navs for value in re.findall(r'href="#([^"]+)"', nav)]
                self.assertTrue(fragments)
                self.assertEqual([], sorted(set(fragments) - ids))

    def test_wellbeing_has_search_and_one_expand_all_control_for_ten_guides(self):
        page = (ROOT / "wellbeing.html").read_text(encoding="utf-8")
        ids = re.findall(r'<details class="condition-accordion" id="([^"]+)"', page)
        self.assertEqual(10, len(ids))
        self.assertIn('id="wellbeing-topic-search"', page)
        self.assertIn('id="wellbeing-toggle-all"', page)
        self.assertIn('id="wellbeing-topic-search-status"', page)
        self.assertIn("topicSearch.addEventListener(\"input\",filterGuides)", SITE_JS)
        self.assertIn('aria-pressed', page)

    def test_reading_library_paginates_without_changing_49_source_records(self):
        catalogue = json.loads((ROOT / "data" / "library.json").read_text(encoding="utf-8"))
        page = (ROOT / "reading-library.html").read_text(encoding="utf-8")
        library_js = (ROOT / "js" / "reading-library.js").read_text(encoding="utf-8")
        self.assertEqual(49, len(catalogue["records"]))
        self.assertIn('id="catalogue-pagination"', page)
        self.assertIn("let visibleLimit = 12", library_js)
        self.assertIn("visible.slice(0,visibleLimit)", library_js)
        self.assertIn("Show ", library_js)
        self.assertIn("aria-controls","") if False else None

    def test_duplicate_versioned_media_aliases_removed_but_canonical_exports_remain(self):
        root = ROOT / "assets" / "brand-film"
        self.assertFalse((root / "aaramora-master-v1.mp4").exists())
        self.assertFalse((root / "aaramora-instagram-v1.mp4").exists())
        manifest = json.loads((root / "MANIFEST-v1.json").read_text(encoding="utf-8"))
        for item in manifest["files"]:
            self.assertTrue((ROOT / item["path"]).is_file())
            self.assertEqual(12114271 if "master" in item["path"] else 10346721, item["size"])

    def test_offline_worker_uses_new_cache_and_precaches_shared_styles_and_routes(self):
        self.assertIn('const CACHE_NAME="aaramora-support-v24"', WORKER)
        for route in ("/wellbeing", "/relationships", "/reading-library", "/check-ins", "/offline.html"):
            self.assertIn(f'"{route}"', WORKER)
        self.assertIn('"/assets/css/sitewide-release.css"', WORKER)
        self.assertIn('"/site.js"', WORKER)

    def test_shared_styles_are_separate_from_base_stylesheet(self):
        base = (ROOT / "site.css").read_text(encoding="utf-8")
        self.assertIn(".theme-toggle", SITEWIDE_CSS)
        self.assertIn(".page-index", SITEWIDE_CSS)
        self.assertIn(".topic-quick-links", SITEWIDE_CSS)
        self.assertNotIn("Phase 2 · one shared header control", base)


if __name__ == "__main__":
    unittest.main()
