from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
HOME=(ROOT/"index.html").read_text(encoding="utf-8")
WOMEN=(ROOT/"womens-health.html").read_text(encoding="utf-8")
RESEARCH=(ROOT/"research.html").read_text(encoding="utf-8")
HELP=(ROOT/"get-help.html").read_text(encoding="utf-8")
WELLBEING=(ROOT/"wellbeing.html").read_text(encoding="utf-8")
CHECKINS=(ROOT/"check-ins.html").read_text(encoding="utf-8")
SITE_CSS=(ROOT/"site.css").read_text(encoding="utf-8")
SERVICE_WORKER=(ROOT/"service-worker.js").read_text(encoding="utf-8")
class HealthTopicPlacementTests(unittest.TestCase):
    def test_homepage_has_no_unreviewed_womens_health_or_research_sections(self):
        self.assertNotIn('id="womens-health"',HOME)
        self.assertNotIn("evidence-note",HOME)
        self.assertIn('href="/womens-health"',HOME)
        self.assertIn('href="/research"',HOME)
    def test_womens_health_page_is_prominently_marked_draft(self):
        self.assertIn("DRAFT · NOT YET REVIEWED BY A QUALIFIED WOMEN'S-HEALTH CLINICIAN",WOMEN)
        self.assertIn('id="womens-health"',WOMEN)
        for topic in ("PMOS","Endometriosis","Thyroid","anaemia","Preparing for a women's health appointment"):
            self.assertIn(topic.lower(),WOMEN.lower())
    def test_original_womens_health_guides_remain_on_draft_page(self):
        self.assertTrue("pcos" in WOMEN.lower() or "pmos" in WOMEN.lower())
        self.assertIn("Endometriosis",WOMEN)
        self.assertIn("Thyroid",WOMEN)
        self.assertIn("anaemia",WOMEN.lower())
    def test_research_spotlight_is_separate_and_review_pending(self):
        self.assertNotIn("evidence-note",HOME)
        self.assertNotIn("evidence-note",WOMEN)
        self.assertIn("Research spotlight · review pending",RESEARCH)
        self.assertIn("not an individual risk prediction",RESEARCH.lower())
    def test_postpartum_psychosis_urgent_warning_is_retained(self):
        self.assertIn("postpartum psychosis can be a medical emergency",HOME.lower())
        self.assertIn('id="postpartum-psychosis"',HELP)
        self.assertIn('href="tel:112"',HELP)
    def test_understand_guides_are_native_accordions_with_review_status(self):
        self.assertEqual(10, WELLBEING.count('class="condition-accordion"'))
        self.assertEqual(10, WELLBEING.count('class="guide-review-note"'))
        self.assertIn("Clinical review: pending", WELLBEING)
        self.assertIn("Next source check: 24 December 2026", WELLBEING)
        self.assertIn("MENTAL_WELLBEING_AND_WOMENS_HEALTH_RESEARCH.md", WELLBEING)

    def test_understand_guides_have_distinct_precached_visual_motifs(self):
        sprite_path=ROOT/"assets"/"illustrations"/"wellbeing-guide-sprite.svg"
        sprite=sprite_path.read_text(encoding="utf-8")
        motifs=("low-mood","worry","panic","stress","trauma","rumination","sleep","burnout","grief","ocd")
        for guide,motif in zip(("depression","anxiety","panic","stress","trauma","rumination","sleep","burnout","grief","ocd"),motifs):
            with self.subTest(guide=guide):
                self.assertIn(f'id="{motif}"',sprite)
                self.assertIn(f'.condition-accordion[id="{guide}"]>summary:before',SITE_CSS)
        self.assertIn("/assets/illustrations/wellbeing-guide-sprite.svg",SERVICE_WORKER)
        self.assertIn('const CACHE_NAME="aaramora-support-v39"',SERVICE_WORKER)

    def test_understand_links_to_human_support(self):
        self.assertIn("Need a person now?", WELLBEING)
        self.assertIn('href="/get-help"', WELLBEING)

    def test_checkins_womens_health_tools_are_marked_draft(self):
        self.assertIn("DRAFT",CHECKINS)
        self.assertIn("CLINICIAN-REVIEWED",CHECKINS)
        self.assertIn("cycle",CHECKINS.lower())
        self.assertIn("appointment",CHECKINS.lower())
if __name__=="__main__":unittest.main()
