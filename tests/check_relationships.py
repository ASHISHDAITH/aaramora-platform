from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
PAGE=(ROOT/"relationships.html").read_text(encoding="utf-8")
class RelationshipSupportTests(unittest.TestCase):
    def test_relationship_resource_page_is_preserved(self):
        self.assertTrue((ROOT/"relationships.html").is_file())
        self.assertIn("relationship",PAGE.lower())
    def test_unapproved_numbers_are_not_public(self):
        for number in ("1800-89-14416","18008914416","tel:181"):
            self.assertNotIn(number,PAGE)
    def test_immediate_danger_route_uses_112(self):
        self.assertIn('href="tel:112"',PAGE)
    def test_mental_health_support_route_uses_14416(self):
        self.assertIn('href="tel:14416"',PAGE)
    def test_shared_navigation_has_three_primary_items_and_more_group(self):
        nav=PAGE.split('<nav class="main-nav"',1)[1].split("</nav>",1)[0]
        primary=nav.split('<div class="main-nav-primary">',1)[1].split("</div>",1)[0]
        more=nav.split('<div class="nav-more-panel"',1)[1].split("</div>",1)[0]
        self.assertEqual(primary.count("<a "),3)
        self.assertEqual(more.count("<a "),8)
        self.assertIn('href="relationships.html" aria-current="page"',more)
    def test_support_numbers_have_verification_date(self):
        self.assertIn("Last verified 24 November 2026",PAGE)

    def test_unreviewed_hindi_and_marathi_copy_is_not_published(self):
        self.assertIn('<html lang="en">', PAGE)
        self.assertIn(
            "Hindi and Marathi crisis wording remains unpublished until qualified native-speaker review is complete.",
            PAGE,
        )
        self.assertFalse(any(0x0900 <= ord(char) <= 0x097F for char in PAGE))

    def test_relationship_page_has_a_complete_tonight_mode_palette(self):
        self.assertIn('id="tonight-toggle"', PAGE)
        self.assertIn('body[data-theme="tonight"]{', PAGE)
        selectors = (
            ".support", "header", ".safety", ".field select", ".route",
            ".quiz", ".guide", ".guide details", ".script", ".support-card",
            ".concept-search input", ".concept-item", ".concept-body",
            ".relationship-practice", ".relationship-practice-grid article",
            ".relationship-practice-example", ".footer",
        )
        for selector in selectors:
            self.assertIn(f'body[data-theme="tonight"] {selector}', PAGE)
        self.assertIn("color-scheme:dark", PAGE)
        self.assertIn("outline-color:#91C9F0", PAGE)

if __name__=="__main__":
    unittest.main()
