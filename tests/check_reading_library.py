"""Static rights, preservation and navigation checks for the Aaramora reading library."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "reading-library.html").read_text(encoding="utf-8")


class ReadingLibraryChecks(unittest.TestCase):
    def test_all_existing_sections_remain_available(self):
        for anchor in (
            "free-downloads", "scripture-shelf", "workbooks-and-articles",
            "relationship-open-learning", "attachment-books", "faith-wisdom",
            "novels-and-classics", "github-shelves", "licensing",
        ):
            with self.subTest(anchor=anchor):
                self.assertIn(f'id="{anchor}"', HTML)

    def test_original_resources_and_reuse_rules_remain(self):
        for phrase in (
            "Capacity to Connect", "Psychology 2e", "Doing What Matters in Times of Stress",
            "Attachment in Adulthood", "Guru Granth Sahib", "Bhagavad", "Quran",
            "World English Bible", "Dhammapada", "Our reuse checklist", "Never bypass DRM",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, HTML)

    def test_existing_hero_and_credit_remain(self):
        self.assertIn("assets/reading-library-book-still-life.webp", HTML)
        self.assertIn("Original AARAMORA reading-library still life.", HTML)
        self.assertIn("A book does not ask you to hurry; it simply leaves the next page open.", HTML)
        self.assertIn('alt="An open antique book', HTML)

    def test_generated_hero_asset_is_committed_and_nonempty(self):
        hero = ROOT / "assets" / "reading-library-book-still-life.webp"
        self.assertTrue(hero.is_file(), "Generated hero image must be committed")
        self.assertGreater(hero.stat().st_size, 10000)


    def test_catalogue_enhancements_exist(self):
        self.assertIn('id="language-catalogue"', HTML)
        for marker in (
            "catalogue-search", "catalogue-language", "catalogue-tradition",
            "catalogue-access", "catalogue-rights", "catalogue-level",
            "catalogue-format", "catalogue-results", "catalogue-status",
        ):
            with self.subTest(marker=marker):
                self.assertIn(f'id="{marker}"', HTML)
        self.assertIn('fetch(url,{cache:"no-cache"})', HTML)
        self.assertIn('data/library.json', HTML)
        self.assertIn("For reflection and cultural reading, not as treatment.", HTML)

    def test_format_navigation_has_seven_clear_resource_categories(self):
        for kind in ("book", "video", "audiobook", "audio", "article", "blog", "image"):
            with self.subTest(kind=kind):
                self.assertIn(f'data-content-type="{kind}"', HTML)
                self.assertIn(f'data-content-type-link="{kind}"', HTML)
        self.assertIn("selectedContentType", HTML)
        self.assertIn("kindLabels", HTML)

    def test_header_is_opaque_and_support_contacts_are_grouped(self):
        self.assertIn("background:var(--paper)!important", HTML)
        self.assertIn('class="support-link"', HTML)
        self.assertIn('href="tel:14416"', HTML)
        self.assertIn('href="tel:112"', HTML)


    def test_support_contact_targets_have_separation_for_wcag_target_size(self):
        self.assertIn(".support-links{display:flex;align-items:center;gap:24px;flex-wrap:wrap}", HTML)
        self.assertIn("min-height:44px;padding:5px 12px", HTML)

    def test_support_contacts_keep_44px_minimum_height(self):
        self.assertIn(".top .wrap .support-link{min-height:44px;padding:5px 12px}", HTML)

    def test_focused_skip_link_uses_own_topbar_row(self):
        self.assertIn(".skip-link:focus{position:relative;left:auto;top:auto;display:inline-flex;flex-basis:100%;width:max-content;margin-bottom:4px}", HTML)

    def test_format_filter_buttons_use_their_visible_text_and_expose_the_count(self):
        for label, kind in (("All formats", ""), ("Books", "book"), ("Videos", "video"), ("Audiobooks", "audiobook"), ("Audio", "audio"), ("Articles", "article"), ("Blogs", "blog"), ("Images", "image")):
            with self.subTest(label=label):
                self.assertIn(f'data-content-type="{kind}"', HTML)
                self.assertIn(f'>{label}</span>', HTML)
        self.assertIn('badge.className="kind-count"', HTML)
        self.assertNotIn('badge.setAttribute("aria-hidden","true")', HTML)
        self.assertNotIn('button.setAttribute("aria-label",label+', HTML)

    def test_internal_fragment_links_resolve(self):
        ids = set(re.findall(r'\bid="([^"]+)"', HTML))
        fragments = re.findall(r'href="#([^"]+)"', HTML)
        missing = sorted(set(fragments) - ids)
        self.assertEqual([], missing, f"Unresolved page fragments: {missing}")


if __name__ == "__main__":
    unittest.main()
