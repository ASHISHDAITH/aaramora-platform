from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]

class HomepageReleaseTests(unittest.TestCase):
    def test_homepage_has_four_sections_and_six_primary_destinations(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertEqual(4, home.count("<section"))
        self.assertIn('id="hero-actions"', home)
        hero = home.split('<section class="hero"', 1)[1].split("</section>", 1)[0]
        self.assertIn("You don't have to figure everything out today.", hero)
        self.assertEqual(2, hero.count('class="button'))
        self.assertIn('href="wellbeing.html"', hero)
        self.assertIn('href="get-help.html"', hero)
        self.assertIn('href="about.html"', hero)
        self.assertNotIn('id="hero-choices"', hero)
        nav = home.split('<nav class="main-nav"', 1)[1].split("</nav>", 1)[0]
        primary = nav.split('<div class="main-nav-primary">', 1)[1].split("</div>", 1)[0]
        more = nav.split('<div class="nav-more-panel"', 1)[1].split("</div>", 1)[0]
        self.assertEqual(3, primary.count("<a "))
        self.assertEqual(8, more.count("<a "))
        self.assertIn('<summary aria-haspopup="true"', nav)
        for target in ("get-help.html", "wellbeing.html", "tools.html", "relationships.html", "reading-library.html", "trust.html"):
            self.assertIn(target, nav)

    def test_homepage_hero_uses_asymmetric_grid_and_decorative_kiran_wash(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        hero = home.split('<section class="hero"', 1)[1].split("</section>", 1)[0]
        stylesheet = (ROOT / "site.css").read_text(encoding="utf-8")
        self.assertIn('class="hero-gradient-wash"', hero)
        self.assertIn('aria-hidden="true" focusable="false"', hero)
        self.assertIn('class="kiran-glow hero-kiran" aria-hidden="true"', hero)
        self.assertIn("grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr)", stylesheet)
        self.assertIn("@media(min-width:768px)", stylesheet)
        self.assertIn("@media(max-width:767px)", stylesheet)
        self.assertIn("body.home-page[data-theme=\"tonight\"] .hero-kiran", stylesheet)
        self.assertIn('href="wellbeing.html">Explore the guides', hero)
        self.assertIn('href="get-help.html">Find human support', hero)

    def test_homepage_hero_film_is_user_initiated_and_first_party(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('controls preload="none" playsinline', home)
        self.assertIn('poster="/assets/reading-library-book-still-life.webp"', home)
        self.assertIn('src="/assets/brand-film/aaramora-master-16x9.mp4"', home)
        self.assertNotIn(" autoplay", home)
        self.assertTrue((ROOT / "assets/brand-film/aaramora-master-16x9.mp4").is_file())

    def test_homepage_visual_refresh_is_responsive_and_reduced_motion_safe(self):
        stylesheet = (ROOT / "site.css").read_text(encoding="utf-8")
        self.assertIn(".home-page .hero-film video", stylesheet)
        self.assertIn("@media(max-width:820px)", stylesheet)
        self.assertIn("@media(prefers-reduced-motion:reduce)", stylesheet)
        self.assertIn("body.home-page[data-theme=\"tonight\"]", stylesheet)

    def test_homepage_has_relaxation_and_motivation_photo_cards(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        for route, asset, copy in (
            ("gentle-activities.html", "assets/home/relaxation.webp", "Rest &amp; relaxation"),
            ("reading-library.html", "assets/home/encouragement.webp", "Encouragement"),
        ):
            self.assertIn(route, home)
            self.assertIn(asset, home)
            self.assertIn(copy, home)
            self.assertTrue((ROOT / asset).is_file())
        self.assertIn("Illustrative images", home)
        self.assertIn('loading="lazy" decoding="async"', home)

    def test_homepage_photos_are_cached_for_repeat_and_offline_visits(self):
        worker = (ROOT / "service-worker.js").read_text(encoding="utf-8")
        for asset in ('"/assets/home/relaxation.webp"', '"/assets/home/encouragement.webp"'):
            self.assertIn(asset, worker)

    def test_homepage_assets_are_first_party_and_original(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertNotIn('src="https://', home)
        self.assertNotIn('poster="https://', home)
        for text in ("cdn.jsdelivr.net", "images.unsplash.com", "unsplash.com"):
            self.assertNotIn(text, home)
        for asset in ("assets/illustrations/journal.svg", "assets/illustrations/garden.svg", "assets/illustrations/appointment.svg"):
            self.assertIn(asset, home)
            self.assertTrue((ROOT / asset).is_file())

    def test_homepage_has_open_graph_and_seo_assets(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        for tag in ('property="og:title"', 'property="og:description"', 'property="og:image"', 'name="twitter:card"'):
            self.assertIn(tag, home)
        for file in ("favicon.svg", "manifest.webmanifest", "sitemap.xml", "robots.txt", "service-worker.js"):
            self.assertTrue((ROOT / file).is_file())

    def test_active_pages_share_four_item_navigation_and_mobile_toggle(self):
        pages = ("get-help.html", "access-map.html", "tools.html", "trust.html", "privacy.html", "about.html",
                 "gentle-activities.html", "wellbeing.html", "relationships.html", "check-ins.html",
                 "yoga-and-breath.html", "reading-library.html", "womens-health.html", "research.html", "community.html")
        for filename in pages:
            page = (ROOT / filename).read_text(encoding="utf-8")
            nav = page.split('<nav class="main-nav"', 1)[1].split("</nav>", 1)[0]
            primary = nav.split('<div class="main-nav-primary">', 1)[1].split("</div>", 1)[0]
            more = nav.split('<div class="nav-more-panel"', 1)[1].split("</div>", 1)[0]
            self.assertEqual(3, primary.count("<a "), filename)
            self.assertEqual(8, more.count("<a "), filename)
            self.assertIn('<summary aria-haspopup="true"', nav, filename)
            self.assertIn('class="menu-toggle"', page, filename)
            self.assertIn('aria-controls="site-nav"', page, filename)
            self.assertIn('href="relationships.html"', nav, filename)
            self.assertIn('href="reading-library.html"', nav, filename)

    def test_relationship_corner_and_reading_library_are_top_level_routes(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        for target in ("relationships.html", "reading-library.html"):
            self.assertIn('href="' + target + '"', home)
            self.assertTrue((ROOT / target).is_file())

    def test_no_unapproved_public_crisis_number_or_blank_alternative(self):
        for path in ROOT.glob("*.html"):
            page = path.read_text(encoding="utf-8")
            self.assertNotIn("1800-89-14416", page, path.name)
            self.assertNotIn("18008914416", page, path.name)
            self.assertNotIn("tel:181", page, path.name)
            self.assertNotIn("14416</a> or .", page, path.name)
        help_page = (ROOT / "get-help.html").read_text(encoding="utf-8")
        self.assertIn("14416", help_page)
        self.assertIn("112", help_page)
        self.assertIn("24 November 2026", help_page)

    def test_crisis_page_is_precached_for_offline_fallback(self):
        worker = (ROOT / "service-worker.js").read_text(encoding="utf-8")
        for resource in ('"/get-help.html"', '"/offline.html"', '"/site.css"', '"/site.js"'):
            self.assertIn(resource, worker)
        self.assertTrue((ROOT / "offline.html").is_file())

    def test_tools_do_not_persist_or_transmit_user_entries(self):
        page = (ROOT / "tools.html").read_text(encoding="utf-8")
        script = (ROOT / "site.js").read_text(encoding="utf-8")
        for feature in ("tonight-toggle", "safety-plan-form", "words-library", "appointment-form", "appointment-bridge"):
            self.assertIn(feature, page)

        # The only allowed persistent values are the display theme and the
        # one-time Quick exit tooltip flag. No form fields or wellbeing entries
        # may be written to browser storage.
        local_writes = re.findall(r"localStorage\.setItem\((.*?)\)", script)
        session_writes = re.findall(r"sessionStorage\.setItem\((.*?)\)", script)
        self.assertEqual(["'aaramora-theme',val"], local_writes)
        self.assertEqual(["'aaramora-qe-seen','1'"], session_writes)
        self.assertIn("const val=on?'tonight':'day'", script)
        self.assertIn("try{stored=localStorage.getItem('aaramora-theme');}", script)
        self.assertIn("try{tooltipSeen=sessionStorage.getItem('aaramora-qe-seen')==='1';}", script)

        for forbidden in ("sendBeacon", "XMLHttpRequest", "indexedDB", "fetch("):
            self.assertNotIn(forbidden, script)
        self.assertIn("window.print()", script)


    def test_shared_footer_has_four_groups_safe_feedback_and_review_badge(self):
        pages = (
            "about.html", "access-map.html", "check-ins.html", "community.html",
            "gentle-activities.html", "get-help.html", "index.html", "privacy.html",
            "reading-library.html", "relationships.html", "research.html", "tools.html",
            "trust.html", "wellbeing.html", "womens-health.html", "yoga-and-breath.html",
        )
        for filename in pages:
            page = (ROOT / filename).read_text(encoding="utf-8")
            footer = page.split("<footer", 1)[1].split("</footer>", 1)[0]
            self.assertIn('class="footer-wave" aria-hidden="true" focusable="false"', footer, filename)
            self.assertEqual(4, len(re.findall(r'<div class="footer-group [^"]+" role="group"', footer)), filename)
            self.assertIn('href="privacy.html#contact">Send feedback</a>', footer, filename)
            self.assertIn("Your message goes to the site team, not a helpline.", footer, filename)
            self.assertNotIn("mailto:", footer, filename)
            self.assertNotRegex(footer, r'<a[^>]+href=["\'][^"\']*womens-health\.html')
            self.assertIn('<span class="badge-review">Women’s health · In review</span>', footer, filename)

        privacy = (ROOT / "privacy.html").read_text(encoding="utf-8")
        contact = privacy.split('id="contact"', 1)[1].split("</section>", 1)[0]
        self.assertIn("does not submit or deliver a message", contact)
        self.assertIn('href="get-help.html"', contact)
        self.assertIn('href="tel:112"', contact)

        stylesheet = (ROOT / "site.css").read_text(encoding="utf-8")
        self.assertIn("grid-template-columns:repeat(4,minmax(0,1fr))", stylesheet)
        self.assertIn("@media(min-width:768px)", stylesheet)
        self.assertIn("@media(max-width:767px)", stylesheet)
        self.assertIn("body[data-theme=\"tonight\"] .footer-surface", stylesheet)

    def test_footer_disclaimer_and_page_notes_are_preserved(self):
        disclaimer = ("AARAMORA is an information and help-navigation prototype, not therapy, diagnosis or "
                      "emergency response. Last updated 24 November 2026. Hindi and Marathi crisis wording "
                      "remains unpublished until qualified native-speaker review is complete.")
        for filename in ("index.html", "check-ins.html", "reading-library.html", "relationships.html",
                         "wellbeing.html", "yoga-and-breath.html"):
            page = (ROOT / filename).read_text(encoding="utf-8")
            self.assertIn(f'<p class="footer-note">{disclaimer}</p>', page, filename)

        expected_notes = {
            "access-map.html": "Source check: 24 November 2026. No direct appointment or quality verification is implied. Confirm with the provider before travelling.",
            "get-help.html": "AARAMORA is not therapy, medical care or emergency dispatch. Hindi and Marathi translations remain drafts.",
            "tools.html": "Tools are browser-only. There is no account, server-side form submission or saved personal record.",
        }
        for filename, note in expected_notes.items():
            page = (ROOT / filename).read_text(encoding="utf-8")
            self.assertIn(f'<p class="footer-note">{note}</p>', page, filename)
    def test_skip_links_target_a_real_main_landmark_on_every_page(self):
        for path in ROOT.glob("*.html"):
            page=path.read_text(encoding="utf-8")
            match=re.search(r'<a[^>]*class="skip-link"[^>]*href="#([^"]+)"',page)
            if match:
                target=match.group(1)
                self.assertTrue(('id="'+target+'"' in page) or ("id='"+target+"'" in page), path.name)

    def test_find_a_person_pathway_opens_the_pune_access_map(self):
        home=(ROOT/"index.html").read_text(encoding="utf-8")
        before=home.split("<h3>Find a person</h3>",1)[0][-350:]
        self.assertIn('href="access-map.html"',before)
        self.assertIn("25 Pune service listings",home)

    def test_offline_support_card_has_a_quick_exit(self):
        page=(ROOT/"offline.html").read_text(encoding="utf-8")
        self.assertIn('href="about:blank"',page)
        self.assertIn("Quick Exit",page)


    def test_homepage_has_decorative_wavy_section_dividers(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        stylesheet = (ROOT / "site.css").read_text(encoding="utf-8")
        dividers = re.findall(r'<div class="section-divider[^"]*">.*?</div>', home, re.S)
        self.assertEqual(2, len(dividers))
        for divider in dividers:
            self.assertIn('aria-hidden="true"', divider)
            self.assertIn('focusable="false"', divider)
            self.assertIn('fill="var(--parchment)"', divider)
        self.assertEqual(4, home.count("<section"))
        self.assertIn(".home-page .section-divider svg", stylesheet)
        self.assertIn(".home-page .section-divider--sage", stylesheet)
        self.assertIn(".home-page .section-divider--paper", stylesheet)
        self.assertIn('body.home-page[data-theme="tonight"] .section-divider--sage', stylesheet)
        self.assertIn('body.home-page[data-theme="tonight"] .section-divider--paper', stylesheet)


    def test_homepage_pathway_cards_have_three_distinct_tints(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        stylesheet = (ROOT / "site.css").read_text(encoding="utf-8")
        for tint, route in (
            ("tint-sage", "wellbeing.html"),
            ("tint-apricot", "tools.html"),
            ("tint-lavender", "access-map.html"),
        ):
            self.assertIn(f'class="pathway {tint}" href="{route}"', home)
            self.assertIn(f".home-page .pathway.{tint}", stylesheet)
            self.assertIn(f'body.home-page[data-theme="tonight"] .pathway.{tint}', stylesheet)

    def test_homepage_trust_principles_are_icon_badges(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        trust = home.split('<section class="trust-summary"', 1)[1].split("</section>", 1)[0]
        badges = re.findall(r'<span class="trust-badge">', trust)
        self.assertEqual(3, len(badges))
        for phrase in ("Evidence-aware", "Culturally considered", "Privacy-conscious"):
            self.assertIn(f"<span>{phrase}</span>", trust)
        self.assertEqual(3, trust.count('aria-hidden="true" focusable="false"'))
        self.assertIn('aria-label="AARAMORA principles"', trust)
        self.assertIn("No scores or labels", trust)
        self.assertIn("Source links shown", trust)
        self.assertIn("Review status stated", trust)

    def test_card_hover_and_keyboard_focus_use_shared_motion_tokens(self):
        stylesheet = (ROOT / "site.css").read_text(encoding="utf-8")
        for selector in (".quick-card", ".pathway", ".discovery-card", ".support-card"):
            self.assertIn(selector, stylesheet)
        self.assertIn("transition:transform var(--duration) var(--ease-out),box-shadow var(--duration) var(--ease-out)", stylesheet)
        self.assertIn("transform:translateY(-4px)", stylesheet)
        self.assertIn("box-shadow:var(--shadow-card-hover)", stylesheet)
        self.assertIn(".home-page .pathway:hover,.home-page .pathway:focus-visible", stylesheet)
        self.assertIn("@media(prefers-reduced-motion:reduce)", stylesheet)

if __name__ == "__main__":
    unittest.main()
