from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]
LIBRARY_JS = (ROOT / "js" / "reading-library.js").read_text(encoding="utf-8")

class NavigationAndDiscoveryEnhancementTests(unittest.TestCase):
    def read(self, name):
        return (ROOT / name).read_text(encoding="utf-8")

    def main_nav(self, page):
        self.assertIn('<nav class="main-nav"', page, "Main navigation must exist")
        return page.split('<nav class="main-nav"', 1)[1].split("</nav>", 1)[0]

    def test_every_page_with_menu_loads_the_shared_controller(self):
        for path in ROOT.glob("*.html"):
            page = self.read(path.name)
            if 'class="menu-toggle"' not in page:
                continue
            self.assertIn('aria-controls="site-nav"', page, path.name)
            self.assertIn('id="site-nav"', page, path.name)
            self.assertIn('src="/site.js"', page, path.name)

    def test_main_navigation_contains_relationship_and_reading_destinations(self):
        for path in ROOT.glob("*.html"):
            page = self.read(path.name)
            if 'class="menu-toggle"' not in page:
                continue
            nav = self.main_nav(page)
            self.assertEqual(6, nav.count("<a "), path.name)
            self.assertIn('href="/relationships"', nav, path.name)
            self.assertIn('href="/reading-library"', nav, path.name)

    def test_current_navigation_destination_is_identified(self):
        targets = {
            "get-help.html": "/get-help",
            "relationships.html": "/relationships",
            "reading-library.html": "/reading-library",
            "tools.html": "/tools",
            "trust.html": "/trust",
            "wellbeing.html": "/wellbeing",
        }
        for filename, target in targets.items():
            nav = self.main_nav(self.read(filename))
            self.assertIn('href="' + target + '" aria-current="page"', nav)

    def test_shared_menu_supports_escape_and_updates_expanded_state(self):
        script = self.read("site.js")
        self.assertIn('event.key==="Escape"', script)
        self.assertIn('menu.setAttribute("aria-expanded","true")', script)
        self.assertIn('menu.setAttribute("aria-expanded","false")', script)
        self.assertIn('menu.textContent="Close"', script)
        self.assertIn('menu.textContent="Menu"', script)

    def test_mobile_header_preserves_control_order_and_touch_targets(self):
        stylesheet = self.read("site.css")
        shared_stylesheet = self.read("assets/css/sitewide-release.css")
        self.assertIn("min-height:44px;padding:8px clamp(8px,1vw,13px)", stylesheet)
        self.assertIn("min-height:44px;display:inline-flex", stylesheet)
        self.assertIn("min-height:44px;padding:8px 12px", shared_stylesheet)
        self.assertIn(".main-nav{order:2}", shared_stylesheet)
        self.assertIn(".theme-toggle{order:3;min-height:44px", shared_stylesheet)
        self.assertIn(".quick-exit{order:4", shared_stylesheet)
        self.assertIn(".header-inner{display:grid;grid-template-columns:minmax(0,1fr) auto", stylesheet)
        self.assertIn(".header-inner>*{order:0}", stylesheet)

    def test_homepage_exposes_both_existing_learning_destinations(self):
        home = self.read("index.html")
        self.assertIn('href="/relationships">Explore Relationship Corner', home)
        self.assertIn('href="/reading-library">Browse the Reading Library', home)
        self.assertIn("40 relationship concepts", home)
        self.assertIn("49 source-linked catalogue entries", home)
        self.assertIn("A book does not ask you to hurry; it simply leaves the next page open.", home)
        self.assertEqual(4, home.count("<section"))

    def test_library_format_filters_display_live_counts(self):
        page = self.read("reading-library.html")
        for kind in ("book", "video", "audiobook", "audio", "article", "blog", "image"):
            self.assertIn('data-content-type="' + kind + '"', page)
        self.assertIn("Counts show catalogue entries for each format.", page)
        self.assertIn('badge.className = "kind-count"', LIBRARY_JS)
        data = json.loads(self.read("data/library.json"))
        self.assertEqual(49, len(data["records"]))
        expected = {"book", "video", "audiobook", "audio", "article", "blog", "image"}
        available = {kind for record in data["records"] for kind in record.get("contentTypes", [])}
        self.assertEqual(expected, available)

    def test_reading_library_editorial_layout_and_content_baseline(self):
        page = self.read("reading-library.html")
        css = self.read("assets/css/reading-library.css")
        self.assertIn('<body class="reading-library-page">', page)
        self.assertIn('<div class="hero-meta" aria-label="Reading library at a glance">', page)
        self.assertIn("Find a page worth <em>staying with.</em>", page)
        self.assertIn('href="/assets/css/reading-library.css"', page)
        self.assertIn("grid-template-columns:repeat(12,minmax(0,1fr))", css)
        self.assertIn("grid-column:span 4;", css)
        self.assertIn("grid-column:span 6", css)
        self.assertIn("body.reading-library-page .catalog-grid>.catalog-card", css)
        self.assertIn("@media (max-width:700px)", css)
        self.assertIn("body.reading-library-page .catalogue-results", css)
        self.assertIn("grid-column:1/-1", css)
        data = json.loads(self.read("data/library.json"))
        self.assertEqual(49, len(data["records"]))
        self.assertEqual(49, len({record["id"] for record in data["records"]}))
        self.assertEqual(4, len(data["languageGroups"]))
        for kind in ("book", "video", "audiobook", "audio", "article", "blog", "image"):
            self.assertIn('data-content-type="' + kind + '"', page)

    def test_relationship_corner_split_and_original_reading_shelves_remain(self):
        relationships = self.read("relationships.html")
        reflections = self.read("relationship-reflections.html")
        glossary = self.read("relationship-glossary.html")
        library = self.read("reading-library.html")
        faith = self.read("faith-and-wisdom.html")
        self.assertIn("safety comes before relationship advice", relationships.lower())
        self.assertIn("/relationship-reflections", relationships)
        self.assertIn("/relationship-glossary", relationships)
        self.assertIn("attachment protest", glossary.lower())
        self.assertEqual(40, glossary.count('class="concept-item"'))
        self.assertIn("reflect on what happens between you", reflections.lower())
        self.assertIn('id="start-here-title"', library)
        for shelf_id in ("free-downloads", "scripture-shelf", "workbooks-and-articles", "relationship-open-learning", "attachment-books", "faith-wisdom", "novels-and-classics", "github-shelves", "licensing"):
            source = faith if shelf_id in ("scripture-shelf", "faith-wisdom") else library
            self.assertIn('id="' + shelf_id + '"', source)
        data = json.loads(self.read("data/library.json"))
        self.assertEqual(49, len(data["records"]))


    def test_relationship_page_has_one_shared_skip_link(self):
        page = self.read("relationships.html")
        self.assertEqual(1, page.count('class="skip-link"'))
        self.assertNotIn('class="skip"', page)
        self.assertIn('href="#main-content"', page)
        self.assertIn('<main id="main-content">', page)

    def test_legacy_page_specific_menu_handlers_are_removed(self):
        for filename in ("relationships.html", "check-ins.html"):
            page = self.read(filename)
            self.assertNotIn('getElementById("menu-toggle")', page)
            self.assertNotIn('getElementById("navlinks")', page)
            self.assertNotIn('getElementById("quick-exit")', page)

if __name__ == "__main__":
    unittest.main()
