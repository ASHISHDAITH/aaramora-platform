from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]

class HomepageReleaseTests(unittest.TestCase):
    def test_quiet_garden_palette_has_global_day_night_tokens_and_nav_states(self):
        shared = (ROOT / "assets/css/sitewide-release.css").read_text(encoding="utf-8")
        for token in (
            "--paper:#F7F5EF", "--surface:#FFFEFA", "--ink:#26372F",
            "--muted:#52665A", "--forest:#365C49", "--sage:#E9F0E8",
            "--line:#DCE4DA", "--focus:#1E6470",
            "body:not([data-theme=\"tonight\"]) .site-header",
            "body:not([data-theme=\"tonight\"]) .main-nav a[aria-current=\"page\"]",
            "body.home-page:not([data-theme=\"tonight\"]) .hero",
            "body.home-page:not([data-theme=\"tonight\"]) .trust-strip",
            "body[data-theme=\"tonight\"] .site-header",
            "body[data-theme=\"tonight\"] .main-nav a[aria-current=\"page\"]",
            "body.home-page[data-theme=\"tonight\"] .trust-strip",
            "@media(prefers-reduced-motion:reduce)",
        ):
            self.assertIn(token, shared)

    def test_quiet_garden_normal_text_pairs_meet_wcag_aa_contrast(self):
        def luminance(hex_colour):
            channels = [int(hex_colour[i:i+2], 16) / 255 for i in (1, 3, 5)]
            linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
            return .2126 * linear[0] + .7152 * linear[1] + .0722 * linear[2]

        def ratio(foreground, background):
            values = sorted((luminance(foreground), luminance(background)), reverse=True)
            return (values[0] + .05) / (values[1] + .05)

        pairs = (
            ("#26372F", "#F7F5EF"),
            ("#52665A", "#F7F5EF"),
            ("#FFFFFF", "#365C49"),
            ("#29483B", "#E9F0E8"),
            ("#F2F0E6", "#1D2A24"),
            ("#D0D9CE", "#1D2A24"),
            ("#14241B", "#6E9879"),
        )
        for foreground, background in pairs:
            with self.subTest(foreground=foreground, background=background):
                self.assertGreaterEqual(ratio(foreground, background), 4.5)

    def test_homepage_has_four_sections_and_six_primary_destinations(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertEqual(4, home.count("<section"))
        self.assertIn('id="hero-actions"', home)
        hero = home.split('<section class="hero"', 1)[1].split("</section>", 1)[0]
        self.assertIn("You don't have to figure everything out today.", hero)
        self.assertEqual(2, hero.count('class="button'))
        self.assertIn('href="/wellbeing"', hero)
        self.assertIn('href="/get-help"', hero)
        self.assertIn('href="/about"', hero)
        self.assertNotIn('id="hero-choices"', hero)
        nav = home.split('<nav class="main-nav"', 1)[1].split("</nav>", 1)[0]
        self.assertEqual(6, nav.count("<a "))
        for target in ("/get-help", "/wellbeing", "/tools", "/relationships", "/reading-library", "/trust"):
            self.assertIn(target, nav)

    def test_homepage_trust_strip_has_explicit_day_and_night_contrast(self):
        shared = (ROOT / "assets/css/sitewide-release.css").read_text(encoding="utf-8")
        for rule in (
            ".home-page .trust-summary{",
            ".home-page .trust-strip h2{",
            ".home-page .trust-points span{",
            ".home-page .trust-cta{",
            "background:#FCFDF9",
            "color:#244B3A",
            'body.home-page[data-theme="tonight"] .trust-strip h2{',
            'body.home-page[data-theme="tonight"] .trust-points span{',
            'body.home-page[data-theme="tonight"] .trust-cta{',
        ):
            self.assertIn(rule, shared)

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

    def test_homepage_primary_pathways_precede_optional_pause_cards(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        section = home.split('<section class="pathways"', 1)[1].split("</section>", 1)[0]
        journey_position = section.index('class="steps-journey"')
        pause_position = section.index('id="moment-title"')
        self.assertLess(journey_position, pause_position)
        self.assertLess(journey_position, section.index('photos/8055496/'))
        self.assertLess(journey_position, section.index('photos/28806780/'))
        self.assertIn("There is no single right place to begin.", section)
        self.assertIn('aria-label="Three pathways"', section)
        self.assertIn("Find a person", section)

    def test_homepage_explains_choice_without_pressure(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("Every option is optional. No account is needed.", home)
        self.assertIn("Would a quiet moment help?", home)
        self.assertIn("You can try a gentle activity, browse something encouraging, or skip this section.", home)

    def test_homepage_optional_pause_cards_use_real_credited_photography(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        for photo, photographer, source in (
            ("photos/8055496/", "Annushka Ahuja", "a-woman-writing-on-the-notebook-8055496"),
            ("photos/28806780/", "Nele Holemans", "casual-portrait-of-smiling-woman-by-window-28806780"),
        ):
            with self.subTest(photo=photo):
                self.assertIn(photo, home)
                self.assertIn(photographer, home)
                self.assertIn(source, home)
        self.assertIn('srcset="https://images.pexels.com/photos/8055496/', home)
        self.assertIn('srcset="https://images.pexels.com/photos/28806780/', home)
        self.assertIn("Stock photographs used for visual context", home)
        self.assertNotIn("/assets/home/relaxation.webp", home)
        self.assertNotIn("/assets/home/encouragement.webp", home)
        self.assertIn('loading="lazy" decoding="async"', home)

    def test_homepage_remote_stock_photos_are_not_added_to_same_origin_precache(self):
        worker = (ROOT / "service-worker.js").read_text(encoding="utf-8")
        self.assertNotIn("images.pexels.com", worker)
        self.assertNotIn("/assets/home/relaxation.webp", worker)
        self.assertNotIn("/assets/home/encouragement.webp", worker)

    def test_homepage_pathways_use_credited_pexels_photography(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertNotIn('poster="https://', home)
        for text in ("cdn.jsdelivr.net", "images.unsplash.com", "unsplash.com"):
            self.assertNotIn(text, home)

        journey = home.split('<div class="steps-journey"', 1)[1].split('<nav class="extra-start-links"', 1)[0]
        self.assertEqual(3, journey.count('class="step-art"'))
        photo_urls = (
            "images.pexels.com/photos/9871139/",
            "images.pexels.com/photos/7659467/",
            "images.pexels.com/photos/23496508/",
        )
        for photo_url in photo_urls:
            with self.subTest(photo_url=photo_url):
                self.assertIn(photo_url, journey)
        self.assertEqual(3, journey.count('alt=""'))
        self.assertNotIn("/assets/home/pathway-understand.svg", journey)
        self.assertNotIn("/assets/home/pathway-try.svg", journey)
        self.assertNotIn("/assets/home/pathway-find.svg", journey)
        self.assertEqual(3, journey.count('loading="lazy"'))
        for stale_asset in (
            "/assets/home/pathway-understand.webp",
            "/assets/home/pathway-try.webp",
            "/assets/home/pathway-find.webp",
        ):
            self.assertNotIn('src="' + stale_asset + '"', journey)
        for destination in ("/wellbeing", "/tools", "/access-map"):
            self.assertIn('href="' + destination + '"', journey)
        for title in ("Understand", "Try something small", "Find a person"):
            self.assertIn(title, journey)

        self.assertIn('moment-photo--relaxation', home)
        self.assertIn('moment-photo--encouragement', home)
        stylesheet = (ROOT / "site.css").read_text(encoding="utf-8")
        self.assertIn(".home-page .moment-photo--relaxation img{object-position:78% center}", stylesheet)
        self.assertIn(".home-page .moment-photo--encouragement img{object-position:18% center}", stylesheet)

    def test_homepage_discovery_cards_use_credited_photography_and_clean_footer(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        credits = (ROOT / "docs/IMAGE_CREDITS.md").read_text(encoding="utf-8")
        stylesheet = (ROOT / "site.css").read_text(encoding="utf-8")

        self.assertIn("images.pexels.com/photos/4049510/", home)
        self.assertIn("images.pexels.com/photos/36051516/", home)
        self.assertIn('class="discovery-photo discovery-photo--relationships"', home)
        self.assertIn('class="discovery-photo discovery-photo--reading"', home)
        self.assertIn('alt="Two adults talking comfortably on a sofa in a bright living room."', home)
        self.assertIn('alt="A quiet reading nook with books, wooden furniture and houseplants in natural window light."', home)
        self.assertIn("KATRIN BOLOVTSOVA", credits)
        self.assertIn("Laxman Khadka", credits)
        self.assertIn(".home-page .discovery-photo img", stylesheet)
        self.assertIn("aspect-ratio:16/10", stylesheet)
        self.assertIn("position:absolute", stylesheet)
        self.assertIn(".home-page .site-header{", stylesheet)
        self.assertIn('rel="preconnect" href="https://images.pexels.com" crossorigin', home)
        self.assertNotIn("Feedback contact is not configured yet", home)
        self.assertIn('href="/check-ins">Find a starting point</a>', home)
        self.assertIn("Homepage updated 17 December 2026", home)

    def test_sitewide_photo_refresh_uses_credited_responsive_imagery_and_grid_system(self):
        photo_pages = {
            "check-ins.html": ("8055496", "Annushka Ahuja"),
            "relationship-reflections.html": ("37129604", "Huỳnh Như Mavi"),
            "relationship-glossary.html": ("7176174", "SHVETS production"),
            "yoga-and-breath.html": ("4057333", "Cliff Booth"),
            "gentle-activities.html": ("7659467", "Thirdman"),
            "access-map.html": ("32972324", "Mayank Chourasia"),
            "womens-health.html": ("28806780", "Nele Holemans"),
            "research.html": ("15616259", "Willfried Wende"),
            "community.html": ("2962053", "Athena Sandrini"),
            "privacy.html": ("5710672", "Arina Krasnikova"),
            "wellbeing.html": ("28806780", "Nele Holemans"),
        }
        for filename, (photo_id, photographer) in photo_pages.items():
            with self.subTest(page=filename):
                page = (ROOT / filename).read_text(encoding="utf-8")
                self.assertIn(f"images.pexels.com/photos/{photo_id}/", page)
                self.assertIn('class="site-visual-credit"', page)
                self.assertIn(photographer, page)
                self.assertIn('srcset="', page)
                self.assertIn("640w", page)
                self.assertIn("960w", page)
                self.assertIn("1440w", page)
                self.assertIn('sizes="(max-width: 820px) 100vw, 42vw"', page)
                self.assertIn('rel="preconnect" href="https://images.pexels.com" crossorigin', page)
                self.assertIn('loading="eager" fetchpriority="high"', page)

        wellbeing = (ROOT / "wellbeing.html").read_text(encoding="utf-8")
        self.assertIn("images.pexels.com/photos/28806780/", wellbeing)
        self.assertIn("images.pexels.com/photos/17490386/", wellbeing)

        shared = (ROOT / "assets/css/sitewide-release.css").read_text(encoding="utf-8")
        for rule in (
            ".site-visual-credit",
            ".resource-grid",
            ".map-facilities",
            ".service-list",
            ".tool-grid",
            ".activity-grid",
            ".community-grid",
            "@media(max-width:640px)",
            "@media(prefers-reduced-motion:reduce)",
        ):
            self.assertIn(rule, shared)

        worker = (ROOT / "service-worker.js").read_text(encoding="utf-8")
        self.assertIn('const CACHE_NAME="aaramora-support-v49"', worker)


    def test_entire_production_source_has_no_svg_assets_or_markup(self):
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or "dist" in path.parts:
                continue
            if path.suffix.lower() not in {".html", ".css", ".js", ".json", ".webmanifest"}:
                continue
            source = path.read_text(encoding="utf-8", errors="ignore")
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertNotRegex(source, r"(?i)\.svg(?:[?#\s\"']|$)")
                self.assertNotRegex(source, r"(?i)<svg[\s>]")
                self.assertNotIn("image/svg+xml", source.lower())

    def test_homepage_has_open_graph_and_seo_assets(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        for tag in ('property="og:title"', 'property="og:description"', 'property="og:image"', 'name="twitter:card"'):
            self.assertIn(tag, home)
        for file in ("manifest.webmanifest", "sitemap.xml", "robots.txt", "service-worker.js"):
            self.assertTrue((ROOT / file).is_file())

    def test_active_pages_share_six_primary_navigation_destinations_and_mobile_toggle(self):
        pages = ("get-help.html", "access-map.html", "tools.html", "trust.html", "privacy.html", "about.html",
                 "gentle-activities.html", "wellbeing.html", "relationships.html", "check-ins.html",
                 "yoga-and-breath.html", "reading-library.html", "womens-health.html", "research.html", "community.html", "offline.html", "404.html")
        for filename in pages:
            page = (ROOT / filename).read_text(encoding="utf-8")
            nav = page.split('<nav class="main-nav"', 1)[1].split("</nav>", 1)[0]
            self.assertEqual(6, nav.count("<a "), filename)
            self.assertIn('class="menu-toggle"', page, filename)
            self.assertIn('aria-controls="site-nav"', page, filename)
            self.assertIn('href="/relationships"', nav, filename)
            self.assertIn('href="/reading-library"', nav, filename)

    def test_relationship_corner_and_reading_library_are_top_level_routes(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        for href, filename in (("/relationships", "relationships.html"), ("/reading-library", "reading-library.html")):
            self.assertIn('href="' + href + '"', home)
            self.assertTrue((ROOT / filename).is_file())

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
        self.assertIn('localStorage.getItem(THEME_PREFERENCE_KEY)', script)
        self.assertIn('localStorage.setItem(THEME_PREFERENCE_KEY,value)', script)
        self.assertNotIn("sessionStorage", script)
        for forbidden in ("sendBeacon", "XMLHttpRequest"):
            self.assertNotIn(forbidden, script)
        for private_field in ("plan-signs", "plan-steps", "plan-people", "appt-main", "appt-when", "appt-impact"):
            self.assertNotIn('localStorage.setItem("' + private_field, script)
        self.assertIn("window.print()", script)

    def test_homepage_support_routes_are_visible_before_the_header(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        support = home.index('<div class="support-ribbon">')
        header = home.index('<header class="site-header">')
        self.assertLess(support, header)
        ribbon = home[support:header]
        self.assertIn('href="tel:14416"', ribbon)
        self.assertIn('href="tel:112"', ribbon)
        self.assertIn("source checked 13 december 2026", ribbon.lower())
        self.assertIn("source checked 24 november 2026", ribbon.lower())

    def test_feedback_contact_is_honestly_marked_unconfigured(self):
        home=(ROOT/"index.html").read_text(encoding="utf-8")
        self.assertNotIn("Feedback contact is not configured yet.",home)
        self.assertIn('href="/check-ins">Find a starting point</a>',home)
        self.assertNotIn("mailto:?subject",home)

        for filename in ("get-help.html","access-map.html","tools.html","trust.html","privacy.html"):
            page=(ROOT/filename).read_text(encoding="utf-8")
            self.assertIn("Feedback contact is not configured yet.",page,filename)
            self.assertNotIn("mailto:?subject",page,filename)
        trust=(ROOT/"trust.html").read_text(encoding="utf-8")
        self.assertIn("public feedback email address is not configured yet",trust.lower())

    def test_skip_links_target_a_real_main_landmark_on_every_page(self):
        for path in ROOT.glob("*.html"):
            page=path.read_text(encoding="utf-8")
            match=re.search(r'<a[^>]*class="skip-link"[^>]*href="#([^"]+)"',page)
            if match:
                target=match.group(1)
                self.assertTrue(('id="'+target+'"' in page) or ("id='"+target+"'" in page), path.name)

    def test_find_a_person_pathway_opens_the_pune_access_map(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        anchor_start = home.index(
            '<a class="step-path step-path--find" href="/access-map"'
        )
        anchor_end = home.index("</a>", anchor_start)
        pathway = home[anchor_start:anchor_end]
        self.assertIn("Find a person", pathway)
        self.assertIn("25 Pune service listings", pathway)

    def test_offline_support_card_has_a_quick_exit(self):
        page=(ROOT/"offline.html").read_text(encoding="utf-8")
        self.assertIn('href="about:blank"',page)
        self.assertIn("Quick Exit",page)


    def test_relationship_corner_final_pathways_support_faqs_and_privacy(self):
        page = (ROOT / "relationships.html").read_text(encoding="utf-8")
        self.assertEqual(1, len(re.findall(r"<h1\b", page)))
        self.assertIn('class="actions hero-actions"', page)
        self.assertIn('href="#safety"', page)
        self.assertIn('href="/relationship-glossary#concept-library"', page)
        self.assertIn('class="relationship-jump-nav"', page)
        self.assertIn('aria-label="Relationship Corner pathways"', page)

        for question_id in ("s1", "s2", "s3", "s4"):
            self.assertIn('id="' + question_id + '"', page)
        for control in ('id="safety-form"', 'id="safety-output"', 'type="submit"', 'type="reset"'):
            self.assertIn(control, page)
        self.assertIn("A “no” cannot certify that a relationship is safe.", page)
        self.assertIn("Quick Exit does not erase browser history or device/network records.", page)

        self.assertIn('class="support-route support-route-urgent"', page)
        self.assertIn('class="support-route support-route-care"', page)
        self.assertIn('href="tel:112"', page)
        self.assertIn('href="tel:14416"', page)
        self.assertIn("not a specialist domestic-violence service", page)

        faq = page.split('<section class="editorial-section faq-section"', 1)[1].split("</section>", 1)[0]
        self.assertEqual(10, faq.count('class="faq-item"'))
        for topic in (
            "Are my safety-check answers saved or sent?",
            "Does answering “No” mean my relationship is safe?",
            "Can a delayed reply tell me what someone feels?",
            "What does “attachment protest” mean on AARAMORA?",
            "Is trauma bonding the same as missing someone or having a difficult breakup?",
            "Does sharing a password or location prove trust?",
        ):
            self.assertIn(topic, faq)

        self.assertIn("RELATIONSHIPS_RESEARCH.md", page)
        self.assertIn("RELATIONSHIP_CONCEPT_CONTENT_MAP.md", page)
        self.assertIn('href="/relationship-reflections#quizzes"', page)
        self.assertIn('href="/relationship-glossary#relationship-next-steps"', page)
        self.assertIn('id="relationship-final-system"', page)
        self.assertIn('body.relationship-page[data-theme="tonight"]', page)
        self.assertIn('body.relationship-page[data-theme="tonight"] .support-route-label{color:#D8CFC0}', page)
        self.assertIn("@media(max-width:620px)", page)
        self.assertIn("@media(prefers-reduced-motion:reduce)", page)

        script = (ROOT / "js/relationships.js").read_text(encoding="utf-8")
        for forbidden in ("localStorage", "sessionStorage", "sendBeacon", "XMLHttpRequest", "fetch("):
            self.assertNotIn(forbidden, script)


    def test_relationship_corner_uses_credited_photography_and_editorial_grid(self):
        page = (ROOT / "relationships.html").read_text(encoding="utf-8")
        for photo in (
            "photo-1770610272273-a864175928ec",
            "photo-1758525225795-834d6b62a323",
            "photo-1517971129774-8a2b38fa128e",
            "photo-1783816296707-ad75d766c935",
        ):
            self.assertIn(photo, page)
        self.assertEqual(4, page.count("images.unsplash.com/photo-"))

        for photographer in ("JD-Photos", "Vitaly Gariev", "Hannah Olinger", "Alexander Mass"):
            self.assertIn(photographer, page)
        for profile in ("@jd_photo", "@silverkblack", "@hannaholinger", "@alexandermassph"):
            self.assertIn(profile, page)
        self.assertIn("Photographs are illustrative.", page)
        self.assertIn("people shown are not AARAMORA users, staff, or contributors", page)
        self.assertIn('rel="preconnect" href="https://images.unsplash.com"', page)

        hero = page.split('<figure class="hero-art hero-art-photo"', 1)[1].split("</figure>", 1)[0]
        self.assertIn('fetchpriority="high"', hero)
        self.assertIn('alt="A couple sits facing one another', hero)
        self.assertIn("Photo by", hero)

        stories = page.split('<section class="editorial-section relationship-photo-editorial"', 1)[1].split("</section>", 1)[0]
        self.assertEqual(3, stories.count('class="story-photo-frame"'))
        self.assertEqual(3, stories.count('class="photo-credit"'))
        self.assertIn('class="story-card story-card-feature"', stories)
        self.assertIn("story-grid{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(280px,.95fr)", page)
        self.assertIn("@media(max-width:680px)", page)
        self.assertIn("@media(prefers-reduced-motion:reduce)", page)

        security = (ROOT / "vercel.json").read_text(encoding="utf-8")
        self.assertIn("img-src 'self' data: https://images.unsplash.com https://images.pexels.com;", security)



    def test_relationship_corner_visual_refresh_has_credited_images_and_accessible_responsive_design(self):
        page = (ROOT / "relationships.html").read_text(encoding="utf-8")
        visual_css = (ROOT / "assets/css/relationship-visual-refresh.css").read_text(encoding="utf-8")
        worker = (ROOT / "service-worker.js").read_text(encoding="utf-8")
        security = (ROOT / "vercel.json").read_text(encoding="utf-8")

        self.assertIn('href="/assets/css/relationship-visual-refresh.css"', page)
        self.assertIn('rel="preconnect" href="https://images.pexels.com"', page)
        self.assertEqual(4, page.count('src="https://images.pexels.com/photos/'))
        self.assertEqual(4, page.count('srcset="https://images.pexels.com/photos/'))
        self.assertEqual(3, page.count('class="age-stage-image"'))
        self.assertEqual(1, page.count('class="india-love-photo"'))

        for photo_id in ("5306450", "4307800", "5591277", "14769681"):
            self.assertIn(photo_id, page)
        for credit in ("Antoni Shkraba Studio", "Ketut Subiyanto", "Tima Miroshnichenko", "World Sikh Organization of Canada"):
            self.assertIn(credit, page)
        for alt in (
            "Two students work together on schoolwork at a shared desk.",
            "An Indian couple share tea while talking at home.",
            "Family members spend time together in a living room.",
            "Family members in traditional attire talk together on a sofa.",
        ):
            self.assertIn(f'alt="{alt}"', page)
        self.assertIn("Photographs are illustrative.", page)
        self.assertIn("age-stage-image-note", page)

        for token in (
            "--rc-paper:#F6F1E7",
            "--rc-forest:#25483A",
            "--rc-sage:#E4EADF",
            "--rc-blue:#E5EEF0",
            "--rc-clay:#F3E5DD",
            "--rc-plum:#ECE8F1",
        ):
            self.assertIn(token, visual_css)
        for responsive_rule in (
            "@media(max-width:1100px)",
            "@media(max-width:760px)",
            "@media(max-width:680px)",
            "@media(max-width:420px)",
            "@media(prefers-reduced-motion:reduce)",
            'body.relationship-page[data-theme="tonight"]',
            ":focus-visible",
        ):
            self.assertIn(responsive_rule, visual_css)
        self.assertNotIn("transition:all", visual_css.replace(" ", "").lower())
        self.assertIn('"/assets/css/relationship-visual-refresh.css"', worker)
        self.assertIn('const CACHE_NAME="aaramora-support-v49"', worker)
        self.assertIn("images.pexels.com", security)


    def test_relationship_problem_library_and_original_tools(self):
        page = (ROOT / "relationships.html").read_text(encoding="utf-8")
        library = page.split('<section class="editorial-section problem-library-section"', 1)[1].split('<section class="editorial-section relationship-toolkit-section"', 1)[0]
        self.assertEqual(17, library.count('data-problem-card'))
        self.assertEqual(17, library.count('class="problem-card"'))
        self.assertIn('id="problem-search"', library)
        self.assertIn('id="problem-category"', library)
        self.assertIn('id="problem-clear"', library)
        self.assertIn('aria-live="polite"', library)
        self.assertIn('id="problem-no-results"', library)
        for category in ("communication", "connection", "trust", "practical", "intimacy", "family", "safety"):
            self.assertIn('data-category="' + category + '"', library)
        for topic in (
            "Arguments escalate quickly",
            "One pursues; the other withdraws",
            "The same argument keeps returning",
            "Feeling ignored, unseen, or unappreciated",
            "Insecurity, fear of rejection, and repeated reassurance-seeking",
            "Possessiveness, jealousy, and controlling behaviour",
            "Family opposition to a love marriage",
            "Trust has been broken by secrecy or betrayal",
            "Apologies happen, but the behaviour does not change",
            "Household work feels unequal",
            "Arguments about spending, saving, or shared expenses",
            "Different levels of sexual desire or affection",
            "Long-distance contact and texting expectations do not match",
            "Family, in-laws, or friends interfere with decisions",
            "You want different things from the future",
            "Breakup, mixed signals, or uncertainty about contact",
            "Phone monitoring, location control, isolation, threats, or pressure",
        ):
            self.assertIn(topic, library)

        safety_card = library.split('data-category="safety"', 1)[1]
        self.assertIn("not ordinary disagreements", safety_card)
        self.assertIn("Couples communication exercises or joint counselling", safety_card)
        self.assertIn("You do not need to confront the person", safety_card)

        toolkit = page.split('<section class="editorial-section relationship-toolkit-section"', 1)[1].split('<section class="editorial-section relationship-reading-section"', 1)[0]
        self.assertEqual(6, toolkit.count('class="relationship-tool-card'))
        for tool in ("The four-part argument decoder", "The repair receipt", "The mental-load map", "The distance agreement", "The closeness menu", "The conflict reset"):
            self.assertIn(tool, toolkit)
        self.assertIn("not tested interventions", toolkit)

        shelf = page.split('<section class="editorial-section relationship-reading-section"', 1)[1].split('<section class="editorial-section principles-section"', 1)[0]
        shelf_grid = shelf.split('<div class="reading-shelf-grid">', 1)[1].split('</div>', 1)[0]
        self.assertEqual(48, shelf.count('class="reading-shelf-card"'))
        self.assertEqual(48, shelf_grid.count('class="reading-shelf-card"'))
        for source in (
            "Fight Right", "Hold Me Tight", "Set Boundaries, Find Peace",
            "10.1177/0192513X21993856", "PMC10632137", "10.1111/1467-6427.12483",
            "Sexual desire discrepancy", "10.1177/02654075221092107",
            "WHO handbook", "When couples therapy may be unsafe",
        ):
            self.assertIn(source, shelf)

        self.assertIn('/js/relationship-problems.js', page)
        script = (ROOT / "js/relationship-problems.js").read_text(encoding="utf-8")
        for forbidden in ("localStorage", "sessionStorage", "sendBeacon", "XMLHttpRequest", "fetch(", "navigator.sendBeacon"):
            self.assertNotIn(forbidden, script)
        self.assertIn('aria-live', page)
        worker = (ROOT / "service-worker.js").read_text(encoding="utf-8")
        self.assertIn('aaramora-support-v49', worker)
        self.assertIn('/js/relationship-problems.js', worker)


    def test_relationship_corner_foundations_loyalty_boundaries_circles_intimacy(self):
        page = (ROOT / "relationships.html").read_text(encoding="utf-8")
        foundations = page.split('<section class="editorial-section relationship-foundations-section"', 1)[1].split('<section class="editorial-section relationship-toolkit-section"', 1)[0]
        self.assertEqual(10, foundations.count('class="foundation-card"'))
        for topic_id in (
            "loyalty-agreements", "boundaries-autonomy", "social-media-life",
            "friends-family-circle", "trust-privacy", "care-responsiveness",
            "romance-affection", "sexual-wellbeing", "life-changes", "shared-rhythm",
        ):
            self.assertIn('id="' + topic_id + '"', foundations)
        for concept in (
            "Loyalty and relationship agreements",
            "Personal boundaries and freedom",
            "Online boundaries, public posts and private messages",
            "Friends, family, former partners and social circles",
            "Building trust without surveillance",
            "Everyday care and emotional support",
            "Keeping romance alive without a performance checklist",
            "Sexual life, desire and consent",
            "When life changes the relationship",
            "Shared rituals and relationship maintenance",
        ):
            self.assertIn(concept, foundations)
        for distinction in (
            "Loyalty is not possession",
            "Privacy is not proof of betrayal",
            "Public romance is not private care",
            "Care is more than advice",
            "Fair is not always fifty-fifty",
            "Intimacy is not a performance",
            "Agreements can expire",
            "One partner cannot be every support",
        ):
            self.assertIn(distinction, foundations)
        self.assertIn("Consensual non-monogamy is based on informed, voluntary agreements.", foundations)
        self.assertIn("A person can have private messages, friendships, and a device passcode", foundations)
        self.assertIn("Consent is specific, voluntary, and can be withdrawn at any point.", foundations)
        self.assertIn("The relationship agreement refresh", foundations)
        self.assertIn("do not use a joint agreement exercise to negotiate around threats", foundations)
        self.assertIn('aria-label="Relationship topics"', foundations)
        self.assertIn('aria-labelledby="relationship-foundations-title"', foundations)
        self.assertIn("body.relationship-page[data-theme=\"tonight\"] .foundation-card", page)

        shelf = page.split('<section class="editorial-section relationship-reading-section"', 1)[1].split('<section class="editorial-section principles-section"', 1)[0]
        for source in (
            "10.1111/jftr.12205", "10.1111/jmft.70074",
            "10.1186/s40359-026-04128-x", "10.1111/pere.12450",
            "10.1016/j.copsyc.2023.101652",
            "rainn.org/share-the-facts/consent-101",
            "10.1007/978-3-319-59698-3", "10.1177/01461672231180450",
            "10.1093/oxfordhb/9780197524718.013.17",
            "10.1007/s10508-025-03334-9", "10.1017/9781009381949.023",
        ):
            self.assertIn(source, shelf)

    def test_relationship_corner_flag_spectrum_and_do_dont_guide(self):
        page = (ROOT / "relationships.html").read_text(encoding="utf-8")
        flags = page.split('<section class="editorial-section relationship-signal-section"', 1)[1].split('<section class="editorial-section relationship-toolkit-section"', 1)[0]
        self.assertEqual(3, flags.count('class="flag-spectrum-card flag-'))
        for title in ("Green flags, yellow flags and red flags.", "Room to be yourself.", "Something needs attention.", "Power, fear or harm."):
            self.assertIn(title, flags)
        self.assertIn("a flag is a prompt to notice behaviour, not a diagnosis", flags)
        self.assertIn("serious harm does not need to happen repeatedly", flags)
        for topic in (
            "Your “no” is respected.", "Privacy is respected.", "Independent lives are welcome.",
            "Jealousy becomes checking.", "Apologies repeat without change.",
            "Threats or intimidation.", "Physical harm or sexual coercion.",
            "Surveillance and digital control.", "Isolation.", "Financial or practical control.",
            "Stalking or image abuse.",
        ):
            self.assertIn(topic, flags)
        self.assertEqual(3, flags.count('class="boundary-response boundary-response-'))
        self.assertIn("Notice what happens after you set a boundary.", flags)
        self.assertIn('class="do-panel"', flags)
        self.assertIn('class="dont-panel"', flags)
        self.assertIn("Do this. Avoid that.", flags)
        self.assertIn("do not rely on a couples exercise or confrontation", flags)
        self.assertIn('href="#human-support"', flags)
        self.assertIn('href="tel:112"', page)
        self.assertIn('href="tel:14416"', page)

        shelf = page.split('<section class="editorial-section relationship-reading-section"', 1)[1].split('<section class="editorial-section principles-section"', 1)[0]
        for source in (
            "thehotline.org/resources/green-flags-in-a-relationship",
            "canada.ca/en/women-gender-equality",
            "loveisrespect.org/dating-basics-for-healthy-relationships/warning-signs-of-abuse",
            "youth.gov/youth-topics/teen-dating-violence/characteristics",
            "mass.gov/info-details/what-does-a-healthy-relationship-look-like",
            "gottman.com/blog/the-four-horsemen-in-action-and-what-to-do-instead",
            "rainn.org/share-the-facts/consent-101",
        ):
            self.assertIn(source, shelf)

    def test_sitewide_signal_editorial_layer_is_shared(self):
        css = (ROOT / "site.css").read_text(encoding="utf-8")
        for rule in (
            "/* Signal is an explicit variant, not the default for every page. */",
            "--signal-navy:#0D2B3E",
            "--signal-emerald:#39C98D",
            "body:is(.reading-library-page,.faith-and-wisdom-page) .hero",
            ".signal-panel{",
            ".signal-card{",
            ".signal-track{",
            "figure.site-visual--signal",
            "prefers-reduced-motion:reduce",
        ):
            self.assertIn(rule, css)

        for page_name in (
            "index.html", "get-help.html", "wellbeing.html", "tools.html",
            "relationships.html", "relationship-glossary.html",
            "reading-library.html", "womens-health.html", "yoga-and-breath.html",
            "trust.html", "privacy.html",
        ):
            page_html = (ROOT / page_name).read_text(encoding="utf-8")
            self.assertIn('href="/site.css"', page_html, page_name)


    def test_relationship_guidance_is_age_aware_and_evidence_limited(self):
        page = (ROOT / "relationships.html").read_text(encoding="utf-8")
        age = page.split('id="relationship-age-stages"', 1)[1].split('<section class="editorial-section relationship-toolkit-section"', 1)[0]
        self.assertEqual(3, age.count('class="age-stage-card age-stage-'))
        for label in ("AGES 14–18", "AGES 18–24", "AGES 24+"):
            self.assertIn(label, age)
        for phrase in (
            "Different ages. Different pressures.",
            "learning guides, not maturity tests",
            "Learning what respect feels like",
            "Building a life while building connection",
            "Keeping the relationship fair as life gets fuller",
            "situationship uncertainty",
            "dating-app fatigue",
            "Ghosting or breadcrumbing",
            "invisible labour",
            "monthly “life admin” conversation",
            "financial conversations",
            "before you reply",
            "what have we actually agreed",
            "Who owns each task from noticing",
            "14–18",
            "trusted adult",
            "school counsellor",
            "private images",
            "do not forward or repost",
            "For anyone under 18",
            "AGES 14–18",
        ):
            self.assertIn(phrase.lower(), age.lower())
        self.assertIn("For immediate danger in India, call 112.", age)
        self.assertIn("Tele-MANAS 14416 is for mental-health support, not a specialist dating-violence service.", age)
        self.assertIn("No score, no stored answers", age)
        self.assertIn("not a forecast for an individual couple", age)
        self.assertIn("when there is fear, violence, coercion, stalking, sexual pressure or deliberate isolation", age.lower())

        shelf = page.split('<section class="editorial-section relationship-reading-section"', 1)[1].split('<section class="editorial-section principles-section"', 1)[0]
        for source in (
            "10.1177/15248380241227457",
            "unicef.org/india/stories/tips-parents-and-caregivers-support-adolescents",
            "10.1111/pere.12566",
            "10.1080/15332691.2025.2500944",
            "10.1007/s43545-024-01042-0",
            "10.3390/soc16020042",
            "10.1037/bul0000342",
            "10.1002/jcpy.1430",
            "10.1186/s12889-025-22059-x",
            "10.1037/cfp0000240",
        ):
            self.assertIn(source, shelf)


    def test_relationship_insecurity_possessiveness_and_love_marriage_india_guide(self):
        page = (ROOT / "relationships.html").read_text(encoding="utf-8")
        library = page.split('<section class="editorial-section problem-library-section"', 1)[1].split('<section class="editorial-section india-love-marriage-section"', 1)[0]
        self.assertIn("Insecurity, fear of rejection, and repeated reassurance-seeking", library)
        self.assertIn("Possessiveness, jealousy, and controlling behaviour", library)
        self.assertIn("a person can feel jealous and still respect another person's autonomy", library.lower())
        self.assertIn("demanding proof through passwords, location access", library.lower())
        self.assertIn("Family opposition to a love marriage", library)
        self.assertIn('href="#india-love-marriage-guide"', library)

        india = page.split('<section class="editorial-section india-love-marriage-section"', 1)[1].split('<section class="editorial-section relationship-foundations-section"', 1)[0]
        self.assertEqual(6, india.count('class="india-love-card'))
        for section in (
            "INTER-CASTE RELATIONSHIPS",
            "INTER-RELIGIOUS RELATIONSHIPS",
            "FAMILY CONVERSATION",
            "SAFETY FIRST",
            "LEGAL INFORMATION",
        ):
            self.assertIn(section, india)
        for important in (
            "Can both partners speak about caste identity without denial",
            "Does either person expect conversion?",
            "Before trying to convince the family",
            "conversion demand",
            "confinement",
            "forced marriage",
            "Do not arrange a family meeting, mediation or confrontation when someone has threatened harm.",
            "call 112",
            "Special Marriage Act, 1954",
            "30 days",
            "public notice",
            "family or community consent is not required",
            "The judgment's directions do not prove that a particular local cell or helpline is currently operating.",
            "not a guide to underage marriage",
            "This page is general information, not legal advice",
        ):
            self.assertIn(important.lower(), india.lower())
        for legal_link in (
            "special_marriage_act.pdf",
            "nalsa.gov.in/legal-aid/",
            "19702_2017_Judgement",
            "25061_2020_39_31_25989_Judgement",
            "3158_2018_Judgement",
        ):
            self.assertIn(legal_link.lower(), india.lower())

        shelf = page.split('<section class="editorial-section relationship-reading-section"', 1)[1].split('<section class="editorial-section principles-section"', 1)[0]
        for source in (
            "s44159-021-00011-1",
            "PMC8895702",
            "10.1177/2455328X241253356",
            "10.1111/jomf.70091",
            "Shafin Jahan v. Asokan",
            "Laxmibai Chandaragi",
            "Shakti Vahini v. Union of India",
            "The Special Marriage Act, 1954",
            "Free legal services through NALSA",
        ):
            self.assertIn(source, shelf)


    def test_every_public_route_has_a_contextual_visual_and_site_visual_component(self):
        pages = (
            "index.html","get-help.html","about.html","access-map.html","check-ins.html",
            "community.html","gentle-activities.html","offline.html","privacy.html",
            "reading-library.html","faith-and-wisdom.html","relationships.html",
            "relationship-reflections.html","relationship-glossary.html","research.html",
            "tools.html","trust.html","wellbeing.html","womens-health.html",
            "yoga-and-breath.html","404.html",
        )
        for filename in pages:
            page = (ROOT / filename).read_text(encoding="utf-8")
            images = re.findall(r"<img\b([^>]*)>", page, flags=re.I)
            posters = re.findall(r"<video\b([^>]*)>", page, flags=re.I)
            has_poster = any(re.search(r"\bposter=[\"'][^\"']+[\"']", attrs, flags=re.I) for attrs in posters)
            self.assertTrue(images or has_poster, filename + " needs a meaningful image or film poster")

            for attrs in images:
                src_match = re.search(r"\bsrc=[\"']([^\"']+)[\"']", attrs, flags=re.I)
                self.assertIsNotNone(src_match, filename)
                src = src_match.group(1)
                if not src.startswith(("https://", "http://", "data:")):
                    self.assertTrue((ROOT / src.lstrip("/")).is_file(), filename + ": " + src)
                self.assertRegex(attrs, r"\balt=[\"'][^\"']*[\"']", filename)
                self.assertRegex(attrs, r"\bwidth=[\"']\d+[\"']", filename)
                self.assertRegex(attrs, r"\bheight=[\"']\d+[\"']", filename)

        stylesheet = (ROOT / "site.css").read_text(encoding="utf-8")
        self.assertIn("figure.site-visual", stylesheet)
        self.assertIn("@media(max-width:820px)", stylesheet)
        self.assertIn('body[data-theme="tonight"] figure.site-visual', stylesheet)
        self.assertIn("@media(prefers-reduced-motion:reduce)", stylesheet)

        design = (ROOT / "design.md").read_text(encoding="utf-8")
        for standard in ("Sandhya Editorial", "Signal Editorial", "Photography-only image system",
                         "Accessibility, privacy and content safety", "Route-to-visual map"):
            self.assertIn(standard, design)

    def test_sitewide_visual_assets_are_photographic_and_precached(self):
        worker = (ROOT / "service-worker.js").read_text(encoding="utf-8")
        self.assertIn('const CACHE_NAME="aaramora-support-v49";', worker)
        for asset in (
            "/assets/reading-library-book-still-life.webp",
            "/assets/reading-library/covers/ramcharitmanas-illustrated-page.webp",
            "/assets/reading-library/covers/openstax-psychology-2e-title-page.webp",
        ):
            self.assertIn('"' + asset + '"', worker)
            self.assertTrue((ROOT / asset.lstrip("/")).is_file())
        self.assertNotIn("assets/home/relaxation.webp", worker)
        self.assertNotIn("assets/home/encouragement.webp", worker)
        for page in ("index.html", "get-help.html", "wellbeing.html", "tools.html",
                     "relationships.html", "reading-library.html", "trust.html"):
            source = (ROOT / page).read_text(encoding="utf-8")
            self.assertNotRegex(source, r'<img[^>]+src="[^"]+\\.svg')

    def test_root_design_system_tokens_match_production_css(self):
        design = (ROOT / "design.md").read_text(encoding="utf-8")
        stylesheet = (ROOT / "site.css").read_text(encoding="utf-8")
        for token, value in (
            ("--paper", "#F6F1E7"),
            ("--surface", "#FFFEFA"),
            ("--ink", "#253A30"),
            ("--muted", "#536157"),
            ("--forest", "#25483A"),
            ("--sage", "#E4EADF"),
            ("--line", "#D8DFD4"),
            ("--turmeric", "#D7A12C"),
            ("--focus", "#17608C"),
            ("--signal-navy", "#0D2B3E"),
            ("--signal-emerald", "#39C98D"),
            ("--signal-cyan", "#59C8E9"),
        ):
            self.assertIn(token, stylesheet)
            self.assertIn(value, stylesheet)
            self.assertIn(value, design)
        self.assertIn("AARAMORA — Visual Design System", design)
        self.assertIn("Figma", design)



    def test_design_md_is_applied_across_shared_site_layout(self):
        stylesheet = (ROOT / "site.css").read_text(encoding="utf-8")
        self.assertIn("--content-gutter:clamp(36px,5vw,72px)", stylesheet)
        self.assertIn("--font-sans:Arial", stylesheet)
        self.assertIn("--font-serif:Georgia,serif", stylesheet)
        self.assertIn("main :where(h1,h2,h3,h4)", stylesheet)
        self.assertIn("main :where(.button,.btn,.quiet-button,.smallbtn,button)", stylesheet)
        self.assertIn("min-height:44px", stylesheet)
        self.assertIn('body[data-theme="tonight"] main', stylesheet)
        self.assertIn("@media(max-width:820px)", stylesheet)
        self.assertIn("@media(prefers-reduced-motion:reduce)", stylesheet)
        self.assertIn("figure.site-visual--signal", stylesheet)

    def test_main_navigation_marks_current_destination(self):
        route_targets = {
            "index.html": None,
            "get-help.html": "/get-help",
            "access-map.html": "/get-help",
            "check-ins.html": "/tools",
            "community.html": "/relationships",
            "gentle-activities.html": "/wellbeing",
            "offline.html": None,
            "404.html": None,
            "privacy.html": "/trust",
            "reading-library.html": "/reading-library",
            "faith-and-wisdom.html": "/reading-library",
            "relationships.html": "/relationships",
            "relationship-reflections.html": "/relationships",
            "relationship-glossary.html": "/relationships",
            "research.html": "/trust",
            "tools.html": "/tools",
            "trust.html": "/trust",
            "wellbeing.html": "/wellbeing",
            "womens-health.html": "/wellbeing",
            "yoga-and-breath.html": "/wellbeing",
        }
        for filename, target in route_targets.items():
            html = (ROOT / filename).read_text(encoding="utf-8")
            nav = re.search(r"<nav\b[^>]*class=[\"'][^\"']*main-nav[^\"']*[\"'][^>]*>(.*?)</nav>", html, flags=re.I | re.S)
            self.assertIsNotNone(nav, filename)
            if filename == "offline.html":
                self.assertIn("Offline support", html)
            current = re.findall(r"<a\b([^>]*aria-current=[\"']page[\"'][^>]*)>", nav.group(1), flags=re.I)
            if target is None:
                self.assertEqual(0, len(current), filename)
                if filename == "index.html":
                    self.assertRegex(html, r'<a\b[^>]*class=["\']brand["\'][^>]*aria-current=["\']page["\']')
            else:
                self.assertEqual(1, len(current), filename)
                self.assertIn(target, current[0], filename)


    def test_page_specific_styles_use_canonical_sandhya_tokens(self):
        library = (ROOT / "assets/css/reading-library.css").read_text(encoding="utf-8")
        relationship = (ROOT / "assets/css/relationship-visual-refresh.css").read_text(encoding="utf-8")
        for token in ("--paper:#F6F1E7", "--ink:#253A30", "--forest:#25483A",
                      "--sage:#E4EADF", "--line:#D8DFD4", "--muted:#536157",
                      "--focus:#17608C", "--library-container:1120px"):
            self.assertIn(token, library)
        for token in ("--rc-paper:#F6F1E7", "--rc-ink:#253A30", "--rc-forest:#25483A",
                      "--rc-sage:#E4EADF", "--rc-line:#D8DFD4", "--rc-muted:#536157",
                      "--rc-gold:#D7A12C"):
            self.assertIn(token, relationship)

    def test_internal_visual_report_uses_shared_tokens_but_is_not_indexed(self):
        report = (ROOT / "research" / "visual-report.html").read_text(encoding="utf-8")
        self.assertIn('<meta name="robots" content="noindex,nofollow">', report)
        self.assertIn('<link rel="stylesheet" href="/site.css">', report)
        self.assertIn('<title>A Place Within — Visual Concept Report | AARAMORA</title>', report)
        self.assertIn("--paper:#F6F1E7", report)
        self.assertIn("--ink:#253A30", report)


    def test_shared_peaceful_sage_palette_covers_day_night_and_navigation(self):
        shared = (ROOT / "assets/css/sitewide-release.css").read_text(encoding="utf-8")
        manifest = json.loads((ROOT / "manifest.webmanifest").read_text(encoding="utf-8"))
        favicon = (ROOT / "assets/reading-library-book-still-life.webp").read_bytes()

        for token in (
            "--paper:#F4F7F2",
            "--surface:#FCFDF9",
            "--ink:#263C34",
            "--muted:#5D7166",
            "--forest:#426754",
            "--sage:#E6EEE7",
            "--line:#D9E3DB",
            "--turmeric:#B99A58",
            "--focus:#1E6470",
            'body:not([data-theme="tonight"]) .site-header',
            'body:not([data-theme="tonight"]) .main-nav a',
            'body[data-theme="tonight"] .site-header',
            "body.relationship-page",
            "body.reading-library-page",
            'body[data-theme="tonight"]',
        ):
            self.assertIn(token, shared)

        self.assertEqual("#F6F3EB", manifest["background_color"])
        self.assertEqual("#F6F3EB", manifest["theme_color"])
        self.assertGreater(len(favicon), 10000)
        self.assertEqual("/assets/reading-library-book-still-life.webp", manifest["icons"][0]["src"])
        self.assertEqual("image/webp", manifest["icons"][0]["type"])

        home = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('name="theme-color" content="#F4F7F2"', home)

if __name__ == "__main__":
    unittest.main()


    def test_whole_site_finish_has_readable_hierarchy_and_visible_focus_in_both_themes(self):
        shared = (ROOT / "assets/css/sitewide-release.css").read_text(encoding="utf-8")
        for marker in (
            "AARAMORA · Whole-site finish pass",
            'body[data-theme="day"] :is(a,button,input,select,textarea,summary):focus-visible',
            'body[data-theme="tonight"] :is(a,button,input,select,textarea,summary):focus-visible',
            "max-width:68ch",
            "min-height:44px",
            "prefers-reduced-motion:reduce",
            "scroll-margin-top:7rem",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, shared)

    def test_service_worker_cache_matches_final_visual_release(self):
        worker = (ROOT / "service-worker.js").read_text(encoding="utf-8")
        self.assertIn('const CACHE_NAME="aaramora-support-v49"', worker)

