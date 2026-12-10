from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
PAGE = (ROOT / "quiet-space.html").read_text(encoding="utf-8")
SCRIPT = (ROOT / "quiet-space.js").read_text(encoding="utf-8")
STYLE = (ROOT / "quiet-space.css").read_text(encoding="utf-8")
WORKER = (ROOT / "service-worker.js").read_text(encoding="utf-8")


class QuietSpaceTests(unittest.TestCase):
    def test_page_is_linked_from_tools_and_gentle_activities(self):
        tools = (ROOT / "tools.html").read_text(encoding="utf-8")
        activities = (ROOT / "gentle-activities.html").read_text(encoding="utf-8")
        self.assertIn('href="quiet-space.html"', tools)
        self.assertIn('href="quiet-space.html"', activities)

    def test_page_has_explicit_india_support_routes(self):
        for number in ("14416", "112"):
            self.assertIn(f'href="tel:{number}"', PAGE)
            self.assertIn(number, PAGE)

    def test_audio_is_user_started_and_has_full_controls(self):
        for element_id in ("sound-start", "sound-pause", "sound-stop", "sound-volume"):
            self.assertIn(f'id="{element_id}"', PAGE)
        self.assertNotIn("autoplay", PAGE.lower())
        self.assertIn("AudioContext", SCRIPT)
        self.assertIn("createOscillator", SCRIPT)
        self.assertIn('startButton.addEventListener("click",startSound)', SCRIPT)
        self.assertIn('pauseButton.addEventListener("click",pauseSound)', SCRIPT)
        self.assertIn('stopButton.addEventListener("click",stopSound)', SCRIPT)
        self.assertIn("original ambient", PAGE.lower())

    def test_sound_is_not_marketed_as_a_frequency_treatment(self):
        self.assertIn("healing frequency", PAGE.lower())
        self.assertIn("not therapy or treatment", PAGE.lower())
        self.assertIn("binaural beats", PAGE.lower())
        self.assertIn("2026 review of 10 trials", PAGE.lower())
        self.assertIn("10.1017/neu.2026.10057", PAGE.lower())
        for claim in ("cures anxiety", "heals trauma", "resets brainwaves", "treats insomnia"):
            self.assertNotIn(claim, PAGE.lower())

    def test_puzzle_is_no_score_keyboard_operable_and_has_reset_and_reveal(self):
        self.assertEqual(len(re.findall(r'class="qs-letter"', PAGE)), 25)
        self.assertIn("PAUSE", PAGE)
        tile_matches = re.findall(r'data-row="(\d+)" data-col="(\d+)"[^>]*>([A-Z])</button>', PAGE)
        by_coordinate = {(int(row), int(col)): letter for row, col, letter in tile_matches}
        self.assertEqual("PAUSE", "".join(by_coordinate[position] for position in ((0, 0), (1, 1), (2, 2), (3, 3), (4, 4))))
        self.assertIn('id="puzzle-reset"', PAGE)
        self.assertIn('id="puzzle-reveal"', PAGE)
        self.assertIn('role="group"', PAGE)
        self.assertIn("aria-pressed", PAGE)
        for phrase in ("no timer", "no score"):
            self.assertIn(phrase, PAGE.lower())
        self.assertIn("You found PAUSE", SCRIPT)

    def test_reflection_has_four_optional_steps_and_clear_review_controls(self):
        self.assertEqual(PAGE.count('data-reflection-step'), 4)
        for element_id in (
            "reflection-answer-1",
            "reflection-answer-2",
            "reflection-answer-3",
            "reflection-answer-4",
            "reflection-back",
            "reflection-next",
            "reflection-clear",
            "reflection-review",
            "reflection-edit",
        ):
            self.assertIn(f'id="{element_id}"', PAGE)
        self.assertEqual(PAGE.count('maxlength="1000"'), 4)
        self.assertIn("no chatbot", PAGE.lower())
        self.assertIn("cannot know your full situation", PAGE.lower())

    def test_reflection_script_does_not_store_or_transmit_answers(self):
        for forbidden in (
            "localStorage",
            "sessionStorage",
            "indexedDB",
            "document.cookie",
            "fetch(",
            "XMLHttpRequest",
            "WebSocket",
            "sendBeacon",
        ):
            self.assertNotIn(forbidden.lower(), SCRIPT.lower())
        self.assertIn("note.textContent=", SCRIPT)
        self.assertIn("summary.replaceChildren()", SCRIPT)

    def test_page_has_no_external_audio_or_chat_runtime(self):
        self.assertNotRegex(PAGE.lower(), r'<audio[^>]+src=')
        self.assertNotRegex(PAGE.lower(), r'<script[^>]+src="https?://')
        for term in ("openai.com/v1", "api/chat", "chatbot endpoint", "websocket"):
            self.assertNotIn(term, PAGE.lower() + SCRIPT.lower())

    def test_audio_and_reflection_statuses_are_announced(self):
        self.assertGreaterEqual(PAGE.count('role="status"'), 3)
        self.assertIn('aria-live="polite"', PAGE)
        self.assertIn('for="sound-volume"', PAGE)
        self.assertIn('aria-label="Five by five letter puzzle"', PAGE)

    def test_quiet_space_styles_cover_mobile_tonight_and_reduced_motion(self):
        self.assertIn("@media(max-width:780px)", STYLE)
        self.assertIn("@media(max-width:520px)", STYLE)
        self.assertIn("prefers-reduced-motion:reduce", STYLE)
        self.assertIn('body[data-theme="tonight"]', STYLE)
        self.assertIn("[hidden]", STYLE)

    def test_service_worker_caches_quiet_space_and_version_changes(self):
        self.assertIn('const CACHE_NAME="aaramora-support-v4"', WORKER)
        for path in ('"/quiet-space.html"', '"/quiet-space.css"', '"/quiet-space.js"'):
            self.assertIn(path, WORKER)
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("/quiet-space.html", sitemap)


if __name__ == "__main__":
    unittest.main()
