"""Static rights, preservation and navigation checks for the Aaramora reading library."""
from pathlib import Path
import re
import json
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "reading-library.html").read_text(encoding="utf-8")
CSS = (ROOT / "assets" / "css" / "reading-library.css").read_text(encoding="utf-8")
SITE_CSS = (ROOT / "site.css").read_text(encoding="utf-8")
CATALOGUE = json.loads((ROOT / "data" / "library.json").read_text(encoding="utf-8"))
LIBRARY_JS = (ROOT / "js" / "reading-library.js").read_text(encoding="utf-8")
FAITH_HTML = (ROOT / "faith-and-wisdom.html").read_text(encoding="utf-8")
ALL_READING_HTML = HTML + FAITH_HTML


class ReadingLibraryChecks(unittest.TestCase):
    def test_all_existing_sections_remain_available(self):
        for anchor in (
            "free-downloads", "scripture-shelf", "workbooks-and-articles",
            "relationship-open-learning", "attachment-books", "faith-wisdom",
            "novels-and-classics", "github-shelves", "licensing",
        ):
            with self.subTest(anchor=anchor):
                source = FAITH_HTML if anchor in ("scripture-shelf", "faith-wisdom") else HTML
                self.assertIn(f'id="{anchor}"', source)

    def test_original_resources_and_reuse_rules_remain(self):
        for phrase in (
            "Capacity to Connect", "Psychology 2e", "Doing What Matters in Times of Stress",
            "Attachment in Adulthood", "Guru Granth Sahib", "Bhagavad", "Quran",
            "World English Bible", "Dhammapada", "Our reuse checklist", "Never bypass DRM",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, ALL_READING_HTML)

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
            "catalogue-format", "catalogue-results", "catalogue-status", "catalogue-pagination",
        ):
            with self.subTest(marker=marker):
                self.assertIn(f'id="{marker}"', HTML)
        self.assertIn('fetch(url,{cache:"no-cache"})', LIBRARY_JS)
        self.assertIn('const url = "data/library.json"', LIBRARY_JS)
        self.assertIn("For reflection and cultural reading, not as treatment.", HTML)
        self.assertIn('href="/assets/css/sitewide-release.css"', HTML)
        self.assertIn('class="page-index"', HTML)
        self.assertIn("visibleLimit = 12", LIBRARY_JS)
        self.assertIn('button.setAttribute("aria-controls","catalogue-results")', LIBRARY_JS)

    def test_format_navigation_has_seven_clear_resource_categories(self):
        for kind in ("book", "video", "audiobook", "audio", "article", "blog", "image"):
            with self.subTest(kind=kind):
                self.assertIn(f'data-content-type="{kind}"', HTML)
                self.assertIn(f'data-content-type-link="{kind}"', HTML)
        self.assertIn("selectedContentType", LIBRARY_JS)
        self.assertIn("kindLabels", LIBRARY_JS)

    def test_header_is_opaque_and_support_contacts_are_grouped(self):
        self.assertIn("background:var(--paper)", CSS)
        self.assertIn('class="support-link"', HTML)
        self.assertIn('href="tel:14416"', HTML)
        self.assertIn('href="tel:112"', HTML)


    def test_support_contact_targets_have_separation_for_wcag_target_size(self):
        self.assertIn('class="support-links"', HTML)
        self.assertIn(".support-ribbon-inner", SITE_CSS)
        self.assertIn("min-height:44px", CSS)

    def test_support_contacts_keep_44px_minimum_height(self):
        self.assertIn(".support-link", CSS)
        self.assertIn("min-height:44px", CSS)

    def test_focused_skip_link_uses_own_topbar_row(self):
        self.assertIn(".skip-link:focus", SITE_CSS)

    def test_start_here_entry_point_and_first_party_filter_script(self):
        self.assertIn('id="start-here-title"', HTML)
        self.assertIn('src="/js/reading-library.js"', HTML)
        self.assertIn('href="/faith-and-wisdom"', HTML)

    def test_editorial_layout_uses_one_scoped_responsive_twelve_column_system(self):
        self.assertIn('href="/assets/css/reading-library.css"', HTML)
        self.assertNotRegex(HTML, r"<style")
        self.assertIn("grid-template-columns:repeat(12,minmax(0,1fr))", CSS)
        self.assertIn("grid-column:span 4;", CSS)
        self.assertIn("grid-column:span 6", CSS)
        self.assertIn("grid-column:1/-1", CSS)
        self.assertIn("@media (max-width:1050px)", CSS)
        self.assertIn("@media (max-width:700px)", CSS)
        self.assertIn("body.reading-library-page .catalog-grid>.catalog-card", CSS)
        self.assertIn("body.reading-library-page .start-here ul", CSS)
        self.assertIn("body.reading-library-page .hero-grid", CSS)
        self.assertIn("body.reading-library-page .shelf-nav", CSS)
        self.assertIn("grid-template-columns:repeat(3,minmax(0,1fr))", CSS)
        self.assertIn("grid-template-columns:repeat(2,minmax(0,1fr))", CSS)
        self.assertIn("body.reading-library-page .quick-browse-grid", CSS)
        self.assertIn("body.reading-library-page .shelf-card-art", CSS)
        self.assertIn("body.reading-library-page .record-cover-stage", CSS)
        self.assertIn("body.reading-library-page .grid>.card,", CSS)
        self.assertIn("body.reading-library-page .books>.book,", CSS)
        self.assertIn("grid-column:span 4", CSS)
        self.assertIn("grid-column:span 6", CSS)
        self.assertIn("grid-column:1/-1", CSS)
        tablet_start = CSS.index("@media (max-width:1050px)")
        tablet_end = CSS.index("@media (max-width:900px)", tablet_start)
        mobile_start = CSS.index("@media (max-width:700px)")
        self.assertIn("body.reading-library-page .grid>.card,", CSS[tablet_start:tablet_end])
        self.assertIn("body.reading-library-page .grid>.card,", CSS[mobile_start:])

    def test_library_uses_locked_aaramora_editorial_palette(self):
        expected = (
            "--paper:#F6F1E7", "--ink:#253A30", "--forest:#25483A",
            "--sage:#E4EADF", "--parchment:#FFFEFA", "--line:#D8DFD4",
            "--surface:#FFFEFA", "--muted:#536157", "--muted-meta:#536157",
            "--focus:#17608C", "--library-container:1120px",
        )
        for token in expected:
            with self.subTest(token=token):
                self.assertIn(token, CSS)


    def test_small_metadata_text_meets_wcag_aa_contrast_on_light_surfaces(self):
        def luminance(hex_color):
            channels = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            linear = [
                value / 12.92 if value <= 0.04045
                else ((value + 0.055) / 1.055) ** 2.4
                for value in channels
            ]
            return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]

        def contrast(foreground, background):
            lighter, darker = sorted(
                (luminance(foreground), luminance(background)),
                reverse=True,
            )
            return (lighter + 0.05) / (darker + 0.05)

        self.assertIn("--muted-meta:#536157", CSS)
        for surface in ("#F6F1E7", "#E4EADF", "#FFFEFA"):
            with self.subTest(surface=surface):
                self.assertGreaterEqual(contrast("#536157", surface), 4.5)

    def test_catalogue_uses_three_two_one_grid_without_changing_catalogue_records(self):
        self.assertEqual(49, len(CATALOGUE["records"]))
        self.assertEqual(49, len({record["id"] for record in CATALOGUE["records"]}))
        self.assertIn("grid-column:span 4;", CSS)
        self.assertIn("body.reading-library-page .catalogue-record {grid-column:span 6}", CSS)
        self.assertIn("grid-column:1/-1", CSS)
        self.assertEqual(9, sum(1 for anchor in (
            "language-catalogue", "free-downloads", "faith-wisdom-link",
            "workbooks-and-articles", "relationship-open-learning", "attachment-books",
            "novels-and-classics", "github-shelves", "licensing"
        ) if f'id="{anchor}"' in HTML))

    def test_source_matched_book_covers_are_used_without_invented_jackets(self):
        expected = {
            "hi-ramcharitmanas-wikisource": "ramcharitmanas-illustrated-page.webp",
            "mr-jnaneshwari-wikisource": "jnaneshwari-title-page.webp",
            "bn-gitanjali-1913-wikisource": "gitanjali-bengali-1913-cover.webp",
            "pa-guru-granth-sahib-folio-1": "guru-granth-sahib-opening-folio.webp",
            "or-odia-bhagabata-skandha-1": "odia-bhagabata-title-page.webp",
            "ta-thirukkural-project-madurai": "tirukkural-project-madurai-title-page.webp",
            "openstax-psychology-cc-by": "openstax-psychology-2e-title-page.webp",
        }
        for record_id, image in expected.items():
            with self.subTest(record_id=record_id):
                self.assertIn('"' + record_id + '": {', LIBRARY_JS)
                self.assertIn(image, LIBRARY_JS)
                self.assertTrue((ROOT / "assets" / "reading-library" / "covers" / image).is_file())
        self.assertEqual(4, HTML.count('class="book-feature-grid"'))
        for image in (
            "capacity-to-connect-cover.webp", "openstax-psychology-2e-title-page.webp",
            "who-doing-what-matters-cover.webp", "mental-health-continuum-title-page.webp",
        ):
            with self.subTest(image=image):
                self.assertIn(image, HTML)
                self.assertTrue((ROOT / "assets" / "reading-library" / "covers" / image).is_file())
        self.assertIn("not a modern jacket", LIBRARY_JS)
        self.assertIn("not a jacket cover", LIBRARY_JS)

    def test_rights_metadata_and_editorial_review_remain_available_in_disclosures(self):
        for marker in (
            "Rights and reuse", "Edition, language and accessibility", "Editorial review",
            "record.rights?.jurisdiction", "record.accessibility?.screenReaderNotes",
            "record.editorialReview", "record.verification", "record.provenance?.sourceName",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, LIBRARY_JS)

    def test_catalogue_cards_retain_full_source_and_rights_context(self):
        for marker in (
            "record.contributors", "record.provenance?.sourceName",
            "record.access?.formats", "record.rights?.jurisdiction",
            "record.accessibility?.screenReaderNotes", "record.verification",
            "record.editorialReview", "record.languages", "record.scripts",
            "record.subjects", "record-rights-panel", "record-review-panel",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, LIBRARY_JS)

    def test_catalogue_search_indexes_source_and_contributor_metadata(self):
        for marker in ("contributorSearch", "record.provenance?.sourceName", "record.provenance?.sourceUrl"):
            with self.subTest(marker=marker):
                self.assertIn(marker, LIBRARY_JS)
        self.assertIn("new MutationObserver", LIBRARY_JS)
        self.assertIn("article.catalogue-record", LIBRARY_JS)

    def test_catalogue_has_accessible_empty_and_loading_states(self):
        self.assertIn('aria-busy="true"', HTML)
        self.assertIn('role="status" aria-live="polite"', HTML)
        self.assertIn("catalogue-empty", LIBRARY_JS)
        self.assertIn('setAttribute("aria-busy","false")', LIBRARY_JS)

    def test_service_worker_cache_version_changes_with_catalogue_controller(self):
        worker = (ROOT / "service-worker.js").read_text(encoding="utf-8")
        self.assertIn('const CACHE_NAME="aaramora-support-v43"', worker)
        self.assertIn('"/assets/css/reading-library.css"', worker)
        self.assertIn('"/js/reading-library.js"', worker)

    def test_religion_shelves_are_separated_by_tradition_and_preserve_both_original_sections(self):
        for anchor in (
            "scripture-shelf", "faith-wisdom",
            "tradition-hindu", "tradition-sikh", "tradition-islamic",
            "tradition-christian", "tradition-buddhist", "tradition-jain",
            "tradition-jewish", "tradition-cross-library",
            "tradition-jewish-reader",
        ):
            with self.subTest(anchor=anchor):
                self.assertIn('id="' + anchor + '"', FAITH_HTML)
        for label in ("Hindu", "Sikh", "Islamic", "Christian", "Buddhist", "Jain", "Jewish", "Cross-tradition"):
            with self.subTest(label=label):
                self.assertIn(">" + label + "<", FAITH_HTML)
        self.assertIn('aria-label="Browse spiritual reading by tradition"', FAITH_HTML)
        self.assertIn("faith-and-wisdom-page", FAITH_HTML)

    def test_spiritual_artwork_is_source_linked_and_never_fabricated(self):
        for asset in (
            "ramcharitmanas-illustrated-page.webp",
            "jnaneshwari-title-page.webp",
            "odia-bhagabata-title-page.webp",
            "guru-granth-sahib-opening-folio.webp",
            "quran-manuscript-folio.webp",
            "buddhist-manuscript-folio.webp",
            "kalpa-sutra-jain-page.webp",
            "tanakh-jps-1917-title-page.webp",
            "world-english-bible-title-page.webp",
        ):
            with self.subTest(asset=asset):
                self.assertIn("/assets/reading-library/covers/" + asset, FAITH_HTML)
        self.assertIn("View source, author, date and rights record", FAITH_HTML)
        self.assertIn("local-law review is still required", FAITH_HTML)
        self.assertIn("local preview asset as cleared for production redistribution", FAITH_HTML)
        self.assertIn("not a modern cover", FAITH_HTML)
        self.assertIn("not a printed jacket", FAITH_HTML)
        self.assertIn("not the Dhammapada edition", FAITH_HTML)
        self.assertIn('loading="lazy"', FAITH_HTML)
        self.assertIn('decoding="async"', FAITH_HTML)

    def test_jewish_text_versions_keep_their_item_level_rights_boundary(self):
        self.assertIn("https://www.sefaria.org/texts", FAITH_HTML)
        self.assertIn("About This Text", FAITH_HTML)
        self.assertIn("language edition", FAITH_HTML)
        self.assertIn("JPS Tanakh 1917 title page", FAITH_HTML)
        self.assertIn("public domain in the United States", FAITH_HTML)
        self.assertIn("local-law review is still required", FAITH_HTML)

    def test_dynamic_folio_art_is_mapped_only_to_the_matching_source_record(self):
        self.assertIn('"pa-guru-granth-sahib-folio-1": {', LIBRARY_JS)
        self.assertIn("coverArtByRecord[record.id]", LIBRARY_JS)
        self.assertIn("not a jacket cover", LIBRARY_JS)
        for broad_index in ("wikisource-multilingual", "open-library-discovery", "gretil-indian-texts"):
            with self.subTest(broad_index=broad_index):
                self.assertNotIn('"' + broad_index + '": {', LIBRARY_JS)

    def test_service_worker_refreshes_spiritual_artwork_cache(self):
        worker = (ROOT / "service-worker.js").read_text(encoding="utf-8")
        self.assertIn('const CACHE_NAME="aaramora-support-v43"', worker)
        self.assertIn('"/js/reading-library.js"', worker)

    def test_internal_fragment_links_resolve(self):
        ids = set(re.findall(r'\bid="([^"]+)"', HTML))
        fragments = re.findall(r'href="#([^"]+)"', HTML)
        missing = sorted(set(fragments) - ids)
        self.assertEqual([], missing, f"Unresolved page fragments: {missing}")


    def test_reading_library_has_seven_visual_tradition_entry_points(self):
        expected = {
            "hindu": "jnaneshwari-title-page.webp",
            "sikh": "guru-granth-sahib-opening-folio.webp",
            "islamic": "quran-manuscript-folio.webp",
            "christian": "world-english-bible-title-page.webp",
            "buddhist": "buddhist-manuscript-folio.webp",
            "jain": "kalpa-sutra-jain-page.webp",
            "jewish": "tanakh-jps-1917-title-page.webp",
        }
        for tradition, image in expected.items():
            with self.subTest(tradition=tradition):
                self.assertIn('/faith-and-wisdom#tradition-' + tradition, HTML)
                self.assertIn('/assets/reading-library/covers/' + image, HTML)
                self.assertIn('id="tradition-' + tradition + '"', FAITH_HTML)
                self.assertTrue((ROOT / "assets/reading-library/covers" / image).is_file())
        self.assertEqual(7, HTML.count('class="tradition-index-card"'))

    def test_tradition_previews_identify_historical_art_without_faking_covers(self):
        for disclosure in (
            "not a printed jacket",
            "not a modern edition cover",
            "not the Dhammapada edition",
            "image provenance and edition rights need final review",
            "source title page, manuscript folio or contextual image",
        ):
            with self.subTest(disclosure=disclosure):
                self.assertIn(disclosure, HTML)

    def test_tradition_preview_art_is_precached_for_offline_reading(self):
        worker = (ROOT / "service-worker.js").read_text(encoding="utf-8")
        for image in (
            "jnaneshwari-title-page.webp",
            "guru-granth-sahib-opening-folio.webp",
            "quran-manuscript-folio.webp",
            "world-english-bible-title-page.webp",
            "buddhist-manuscript-folio.webp",
            "kalpa-sutra-jain-page.webp",
            "tanakh-jps-1917-title-page.webp",
        ):
            with self.subTest(image=image):
                self.assertIn(image, worker)


    def test_tradition_visuals_have_alt_text_and_accessibility_fallbacks(self):
        expected_images = (
            "jnaneshwari-title-page.webp",
            "guru-granth-sahib-opening-folio.webp",
            "quran-manuscript-folio.webp",
            "world-english-bible-title-page.webp",
            "buddhist-manuscript-folio.webp",
            "kalpa-sutra-jain-page.webp",
            "tanakh-jps-1917-title-page.webp",
        )
        for image in expected_images:
            with self.subTest(image=image):
                pattern = r'<img[^>]*src="/assets/reading-library/covers/' + re.escape(image) + r'"[^>]*alt="[^"]+"'
                self.assertRegex(FAITH_HTML, pattern)
        self.assertIn("@media(forced-colors:active)", FAITH_HTML)
        self.assertIn(":focus-visible{outline:3px solid Highlight", FAITH_HTML)
        self.assertIn("@media(max-width:390px)", FAITH_HTML)
        self.assertIn("min-height:44px", FAITH_HTML)


    def test_bookshop_discovery_structure_keeps_search_in_hero_and_has_six_visual_shelves(self):
        self.assertEqual(1, HTML.count('id="library-search-input"'))
        self.assertLess(HTML.index('id="library-search-input"'), HTML.index('id="quick-browse-title"'))
        self.assertIn("Browse by interest", HTML)
        self.assertIn('class="quick-browse-grid"', HTML)
        for destination in (
            "#workbooks-and-articles", "#relationship-open-learning",
            "/faith-and-wisdom#faith-wisdom", "#free-downloads",
            "#novels-and-classics", "#github-shelves",
        ):
            with self.subTest(destination=destination):
                self.assertIn('href="' + destination + '"', HTML)
        self.assertEqual(6, HTML.count('class="quick-browse-card"'))

    def test_every_static_book_and_resource_shelf_has_a_descriptive_image(self):
        self.assertGreaterEqual(HTML.count('class="shelf-card-art'), 28)
        for image in (
            "workbook-resource-art.svg", "article-resource-art.svg",
            "open-textbook-resource-art.svg", "relationship-resource-art.svg",
            "psychology-human-relations-art.svg", "attachment-volume-1-art.svg",
            "separation-volume-2-art.svg", "loss-volume-3-art.svg",
            "attachment-in-adulthood-art.svg", "handbook-of-attachment-art.svg",
            "attachment-theory-practice-art.svg", "seven-principles-art.svg",
            "source-library-art.svg",
        ):
            with self.subTest(image=image):
                self.assertIn(image, HTML)
                self.assertTrue((ROOT / "assets" / "reading-library" / "covers" / image).is_file())
        self.assertIn("not publisher-issued cover", HTML)
        self.assertIn("not a book cover", HTML)

    def test_public_svg_assets_are_valid_xml_without_unresolved_paint_values(self):
        for svg_path in (ROOT / "assets").rglob("*.svg"):
            with self.subTest(asset=svg_path.relative_to(ROOT)):
                root = ET.parse(svg_path).getroot()
                for element in root.iter():
                    for attribute, value in element.attrib.items():
                        self.assertNotEqual(
                            "undefined",
                            value.strip().lower(),
                            f"{svg_path.relative_to(ROOT)} has unresolved {attribute}",
                        )

    def test_dynamic_catalogue_has_source_aware_artwork_for_all_49_records(self):
        self.assertEqual(49, len(CATALOGUE["records"]))
        self.assertEqual(49, len({record["id"] for record in CATALOGUE["records"]}))
        self.assertIn("getRecordArtwork(record)", LIBRARY_JS)
        self.assertIn("const exact=coverArtByRecord[record.id]", LIBRARY_JS)
        self.assertIn('class="record-cover-stage ', LIBRARY_JS)
        self.assertIn("not a specific book cover", LIBRARY_JS)
        self.assertIn("not a publisher-issued cover", LIBRARY_JS)
        for record_id, image in (
            ("ur-diwan-e-ghalib-wikisource", "diwan-e-ghalib-original-art.svg"),
            ("fr-comte-monte-cristo-pg", "le-comte-monte-cristo-original-art.svg"),
            ("de-faust-pg", "faust-original-art.svg"),
            ("es-don-quijote-pg", "don-quijote-original-art.svg"),
            ("pt-os-lusiadas-pg", "os-lusiadas-original-art.svg"),
            ("standardebooks-captain-blood", "captain-blood-original-art.svg"),
            ("quran-com-recitation-reader", "quran-manuscript-folio.webp"),
            ("ebible-world-english-audio", "world-english-bible-title-page.webp"),
            ("gurbani-prakash-audio", "guru-granth-sahib-opening-folio.webp"),
            ("suttacentral-buddhist-reader", "buddhist-manuscript-folio.webp"),
        ):
            with self.subTest(record_id=record_id):
                self.assertIn('"' + record_id + '": {', LIBRARY_JS)
                self.assertIn(image, LIBRARY_JS)
                self.assertTrue((ROOT / "assets" / "reading-library" / "covers" / image).is_file())
        self.assertIn("source-library-art.svg", LIBRARY_JS)
        self.assertIn("audio-resource-art.svg", LIBRARY_JS)
        self.assertIn("article-resource-art.svg", LIBRARY_JS)
        self.assertIn("video-resource-art.svg", LIBRARY_JS)
        self.assertIn("image-resource-art.svg", LIBRARY_JS)

    def test_all_new_bookshop_artwork_is_precached_and_cache_is_versioned(self):
        worker = (ROOT / "service-worker.js").read_text(encoding="utf-8")
        self.assertIn('const CACHE_NAME="aaramora-support-v43"', worker)
        for image in (
            "article-resource-art.svg", "audio-resource-art.svg", "image-resource-art.svg",
            "source-library-art.svg", "video-resource-art.svg", "workbook-resource-art.svg",
            "open-textbook-resource-art.svg", "relationship-resource-art.svg",
            "attachment-volume-1-art.svg", "separation-volume-2-art.svg",
            "loss-volume-3-art.svg", "attachment-in-adulthood-art.svg",
            "handbook-of-attachment-art.svg", "attachment-theory-practice-art.svg",
            "seven-principles-art.svg", "psychology-human-relations-art.svg",
            "captain-blood-original-art.svg", "diwan-e-ghalib-original-art.svg",
            "le-comte-monte-cristo-original-art.svg", "faust-original-art.svg",
            "don-quijote-original-art.svg", "os-lusiadas-original-art.svg",
        ):
            with self.subTest(image=image):
                self.assertIn(image, worker)
                self.assertTrue((ROOT / "assets" / "reading-library" / "covers" / image).is_file())
        self.assertIn("library-search-input", HTML)
        self.assertIn("applyLibrarySearch", LIBRARY_JS)

    def test_quick_browse_uses_real_publication_covers_and_library_photography(self):
        html = (ROOT / "reading-library.html").read_text(encoding="utf-8")
        self.assertIn("who-doing-what-matters-cover.webp", html)
        self.assertIn("OL25540563M-L.jpg", html)
        self.assertIn("jnaneshwari-title-page.webp", html)
        self.assertIn("capacity-to-connect-cover.webp", html)
        self.assertIn("OL7361001M-L.jpg", html)
        self.assertIn("Reading_Room_(241477141).jpeg", html)
        self.assertNotIn('src="/assets/reading-library/covers/workbook-resource-art.svg" alt=""', html)
        self.assertNotIn('src="/assets/reading-library/covers/relationship-resource-art.svg" alt=""', html)
        self.assertNotIn('src="/assets/reading-library/covers/don-quijote-original-art.svg" alt=""', html)
        self.assertNotIn('src="/assets/reading-library/covers/source-library-art.svg" alt=""', html)


if __name__ == "__main__":
    unittest.main()
