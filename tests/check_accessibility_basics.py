"""Source-level accessibility regression checks for AARAMORA's shared pages.

These checks verify static HTML contracts only. They do not certify WCAG conformance
or replace browser, screen-reader, magnification, contrast, or user testing.
"""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PageAccessibilityParser(HTMLParser):
    CONTROL_TAGS = {"input", "select", "textarea"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.mains = []
        self.skip_links = []
        self.navs = []
        self.buttons = []
        self.controls = []
        self.labels_for = set()
        self.images_without_alt = []
        self.label_depth = 0
        self.button_stack = []
        self.aria_references = []

    def handle_starttag(self, tag, raw_attrs):
        attrs = dict(raw_attrs)
        element_id = attrs.get("id")
        if element_id:
            self.ids.append(element_id)

        if tag == "main":
            self.mains.append(attrs)

        if tag == "a" and "skip-link" in attrs.get("class", "").split():
            self.skip_links.append(attrs)

        if tag == "nav":
            self.navs.append(attrs)

        if tag == "label":
            self.label_depth += 1
            if attrs.get("for"):
                self.labels_for.add(attrs["for"])

        if tag in self.CONTROL_TAGS:
            control_type = attrs.get("type", "").lower()
            if not (tag == "input" and control_type == "hidden"):
                self.controls.append({
                    "tag": tag,
                    "attrs": attrs,
                    "wrapped_by_label": self.label_depth > 0,
                })

        if tag == "button":
            button = {"attrs": attrs, "text": ""}
            self.buttons.append(button)
            self.button_stack.append(button)

        if tag == "img" and "alt" not in attrs:
            self.images_without_alt.append(attrs)

        for attribute in ("aria-controls", "aria-labelledby", "aria-describedby", "aria-owns"):
            if attrs.get(attribute):
                self.aria_references.extend(attrs[attribute].split())

    def handle_endtag(self, tag):
        if tag == "button" and self.button_stack:
            self.button_stack.pop()
        elif tag == "label" and self.label_depth:
            self.label_depth -= 1

    def handle_data(self, data):
        if self.button_stack:
            self.button_stack[-1]["text"] += data


class SharedPageAccessibilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = {}
        for path in sorted(ROOT.glob("*.html")):
            source = path.read_text(encoding="utf-8")
            if 'class="menu-toggle"' not in source:
                continue
            parser = PageAccessibilityParser()
            parser.feed(source)
            cls.pages[path.name] = (source, parser)

    def test_shared_pages_have_one_skip_link_to_the_single_main_landmark(self):
        self.assertGreaterEqual(len(self.pages), 10)
        for filename, (source, parser) in self.pages.items():
            with self.subTest(page=filename):
                self.assertEqual(1, len(parser.skip_links), "Expected exactly one skip link")
                self.assertEqual("#main-content", parser.skip_links[0].get("href"))
                self.assertEqual(1, len(parser.mains), "Expected exactly one main landmark")
                self.assertEqual("main-content", parser.mains[0].get("id"))
                self.assertLess(
                    source.index('class="skip-link"'),
                    source.index("<header"),
                    "Skip link must occur before the site header",
                )

    def test_shared_pages_declare_document_language_and_viewport(self):
        for filename, (source, parser) in self.pages.items():
            with self.subTest(page=filename):
                self.assertRegex(source, r"<html\b[^>]*\blang=[\"'][a-z]{2,3}(?:-[A-Za-z0-9]+)*[\"']")
                self.assertIn('name="viewport"', source)

    def test_navigation_landmarks_have_accessible_names(self):
        for filename, (_, parser) in self.pages.items():
            for index, nav in enumerate(parser.navs):
                with self.subTest(page=filename, nav=index):
                    self.assertTrue(
                        nav.get("aria-label") or nav.get("aria-labelledby"),
                        "Every nav landmark needs an accessible name",
                    )

    def test_buttons_have_discernible_names(self):
        for filename, (_, parser) in self.pages.items():
            for index, button in enumerate(parser.buttons):
                attrs = button["attrs"]
                name = (
                    attrs.get("aria-label")
                    or attrs.get("aria-labelledby")
                    or attrs.get("title")
                    or button["text"].strip()
                )
                with self.subTest(page=filename, button=index, attrs=attrs):
                    self.assertTrue(name, "Button has no discernible name")

    def test_form_controls_have_programmatic_labels(self):
        for filename, (_, parser) in self.pages.items():
            for index, control in enumerate(parser.controls):
                attrs = control["attrs"]
                has_name = bool(
                    attrs.get("aria-label")
                    or attrs.get("aria-labelledby")
                    or attrs.get("id") in parser.labels_for
                    or control["wrapped_by_label"]
                )
                with self.subTest(page=filename, control=index, attrs=attrs):
                    self.assertTrue(
                        has_name,
                        "Form control needs an associated label or accessible name",
                    )

    def test_image_elements_always_include_alt_attribute(self):
        for filename, (_, parser) in self.pages.items():
            with self.subTest(page=filename):
                self.assertEqual(
                    [],
                    parser.images_without_alt,
                    "Use descriptive alt text for meaningful images and alt=\"\" for decorative images",
                )

    def test_ids_are_unique_and_aria_id_references_resolve(self):
        for filename, (_, parser) in self.pages.items():
            with self.subTest(page=filename):
                duplicates = sorted(
                    value for value in set(parser.ids) if parser.ids.count(value) > 1
                )
                self.assertEqual([], duplicates, f"Duplicate IDs: {duplicates}")
                missing = sorted(set(parser.aria_references) - set(parser.ids))
                self.assertEqual([], missing, f"Unresolved ARIA ID references: {missing}")

    def test_shared_focus_and_reduced_motion_fallbacks_remain(self):
        stylesheet = (ROOT / "site.css").read_text(encoding="utf-8")
        self.assertIn(".skip-link:focus{", stylesheet)
        self.assertIn("left:12px", stylesheet)
        self.assertIn(":focus-visible", stylesheet)
        self.assertIn("@media(prefers-reduced-motion:reduce)", stylesheet)

    def test_shared_menu_retains_keyboard_close_and_expanded_state(self):
        script = (ROOT / "site.js").read_text(encoding="utf-8")
        self.assertIn('if(event.key!=="Escape")return;', script)
        self.assertIn('menu.setAttribute("aria-expanded","true")', script)
        self.assertIn('menu.setAttribute("aria-expanded","false")', script)
        self.assertIn("menu.focus()", script)
        self.assertIn("moreSummary?.focus()", script)

    def test_both_tools_tonight_controls_share_one_theme_state(self):
        tools = (ROOT / "tools.html").read_text(encoding="utf-8")
        self.assertIn('id="tonight-mode-toggle"', tools)
        self.assertEqual(1, tools.count('id="tonight-toggle"'))
        script = (ROOT / "site.js").read_text(encoding="utf-8")
        self.assertIn('document.querySelectorAll(".tonight-mode-toggle,.tonight-floating")', script)
        self.assertIn('nightButtons.forEach(button=>', script)
        self.assertIn("button.setAttribute('aria-pressed',String(on))", script)


if __name__ == "__main__":
    unittest.main()
