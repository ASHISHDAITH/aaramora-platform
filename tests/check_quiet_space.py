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
        self.assertIn('id="puzzle-grid"', PAGE)
        self.assertNotIn('class="qs-letter"', PAGE)
        self.assertIn('id="puzzle-reset"', PAGE)
        self.assertIn('id="puzzle-reveal"', PAGE)
        self.assertIn('id="puzzle-new"', PAGE)
        self.assertIn('role="group"', PAGE)
        self.assertIn("aria-pressed", SCRIPT)
        self.assertIn('tile.type="button"', SCRIPT)
        self.assertIn('tile.setAttribute("aria-label","Row "+(row+1)+", column "+(col+1)+", letter "+letter)', SCRIPT)
        for phrase in ("no timer", "no score", "no streak"):
            self.assertIn(phrase, PAGE.lower())
        self.assertIn("there is no timer", PAGE.lower())
        self.assertIn("no score and no streak", PAGE.lower())

    def test_puzzle_rotates_words_and_builds_a_fresh_connected_grid(self):
        words = re.findall(r'word:"([A-Z]{5})",hint:"[^"]+"', SCRIPT)
        self.assertGreaterEqual(len(words), 8)
        self.assertEqual(len(words), len(set(words)))
        self.assertIn("function makePath()", SCRIPT)
        self.assertIn("function renderPuzzle()", SCRIPT)
        self.assertIn("function startNewPuzzle()", SCRIPT)
        self.assertIn("let answerRevealed=false;", SCRIPT)
        self.assertIn("if(answerRevealed)clearSelection();", SCRIPT)
        self.assertIn("answerRevealed=true;", SCRIPT)
        self.assertIn("const choices=puzzleBank.map((puzzle,index)=>index)", SCRIPT)
        self.assertIn(".filter(index=>index!==currentPuzzleIndex)", SCRIPT)
        self.assertIn("puzzleGrid.replaceChildren()", SCRIPT)
        self.assertIn("currentPath.forEach((cell,index)=>{letters[cell]=currentPuzzle.word[index];})", SCRIPT)
        self.assertIn("if(rowGap>1||colGap>1||(rowGap===0&&colGap===0))", SCRIPT)
        self.assertIn("startNewPuzzle();", SCRIPT)
        self.assertIn('newPuzzleButton.addEventListener("click",startNewPuzzle)', SCRIPT)
        self.assertIn('resetButton.addEventListener("click"', SCRIPT)
        self.assertIn("fresh visit", PAGE.lower())

    def test_puzzle_generation_does_not_persist_or_transmit_play_history(self):
        puzzle_block = SCRIPT.split('const puzzleGrid=document.getElementById("puzzle-grid");', 1)[1].split('const stepsWrapper=', 1)[0]
        for forbidden in ("localStorage", "sessionStorage", "indexedDB", "document.cookie", "fetch(", "XMLHttpRequest", "sendBeacon"):
            self.assertNotIn(forbidden.lower(), puzzle_block.lower())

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

    def test_reflection_support_and_privacy_copy_are_clear_and_always_available(self):
        support_marker = '<div class="qs-support-note qs-reflection-support" id="reflection-support-note" role="note">'
        support_start = PAGE.index(support_marker)
        steps_start = PAGE.index('<div id="reflection-steps">')
        review_start = PAGE.index('<section id="reflection-review"')
        support_end = PAGE.index("</div>", support_start) + len("</div>")
        support = PAGE[support_start:support_end]

        # This note is outside both the step wrapper and the hidden review panel.
        self.assertLess(support_start, steps_start)
        self.assertLess(support_start, review_start)
        self.assertIn('href="tel:14416"', support)
        self.assertIn('href="tel:112"', support)
        self.assertIn("You do not need to finish these questions first", support)
        self.assertIn("not monitored", support)
        self.assertIn("cannot contact anyone for you", support)

        self.assertIn("not send these notes to a server", PAGE)
        self.assertIn("or save them in browser storage", PAGE)
        self.assertIn("until you clear them or close or reload the page", PAGE)
        self.assertIn("Anyone with access to your screen may be able to see them", PAGE)
        self.assertNotIn("stored in your browser", PAGE)

    def test_reflection_review_has_an_edit_action_for_each_answer(self):
        self.assertIn('editButton.textContent="Edit this answer"', SCRIPT)
        self.assertIn('editButton.setAttribute("aria-label","Edit answer: "+heading)', SCRIPT)
        self.assertIn("showStep(index);", SCRIPT)
        self.assertIn("textarea?.focus()", SCRIPT)
        self.assertIn('note.textContent=textarea?.value.trim()||"No note added."', SCRIPT)
        self.assertIn("item.append(title,note,editButton);", SCRIPT)

    def test_reflection_navigation_preserves_answers_until_clear_is_requested(self):
        show_step = SCRIPT.split("function showStep(index){", 1)[1].split("function showReview()", 1)[0]
        self.assertIn("steps.forEach((step,i)=>step.hidden=i!==current);", show_step)
        self.assertNotIn(".value", show_step)
        self.assertIn('back.addEventListener("click",()=>showStep(current-1))', SCRIPT)
        self.assertIn('if(textarea)textarea.value=""', SCRIPT)
        self.assertIn('choice.value=""', SCRIPT)
        self.assertIn("summary.replaceChildren()", SCRIPT)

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

    def test_quiet_space_visual_hierarchy_and_reflection_progress(self):
        self.assertIn('class="page-intro qs-page-intro"', PAGE)
        self.assertIn('class="qs-reflection-progress"', PAGE)
        self.assertIn('id="reflection-progress-label"', PAGE)
        self.assertIn('id="reflection-progress-fill"', PAGE)
        self.assertIn('id="puzzle-target-word" class="qs-target-word"', PAGE)
        self.assertIn('id="puzzle-new"', PAGE)
        self.assertIn('progressLabel.textContent="Step "+(current+1)+" of "+steps.length', SCRIPT)
        self.assertIn('progressFill.style.width=((current+1)/steps.length*100)+"%"', SCRIPT)
        self.assertIn(".qs-puzzle-actions{", STYLE)
        self.assertIn("grid-template-columns:repeat(2,minmax(0,1fr))", STYLE)
        self.assertIn(".qs-reflection-progress{", STYLE)
        self.assertIn('body[data-theme="tonight"].quiet-space-page .qs-progress-track', STYLE)

    def test_gentle_activities_page_has_a_consistent_editorial_layout(self):
        gentle = (ROOT / "gentle-activities.html").read_text(encoding="utf-8")
        site_style = (ROOT / "site.css").read_text(encoding="utf-8")
        self.assertIn('<body class="gentle-activities-page">', gentle)
        self.assertIn('<span class="brand-mark" aria-hidden="true">✺</span>', gentle)
        self.assertIn('class="page-intro gentle-page-intro"', gentle)
        self.assertEqual(gentle.count('class="activity-card"'), 4)
        self.assertIn('class="gentle-destinations-grid"', gentle)
        self.assertIn('class="content-panel gentle-help-panel"', gentle)
        self.assertIn(".gentle-page-intro{", site_style)
        self.assertIn(".gentle-activities-page .activity-card{", site_style)
        self.assertIn(".gentle-destinations-grid{", site_style)
        self.assertIn("prefers-reduced-motion:reduce", site_style)

    def test_service_worker_caches_quiet_space_and_version_changes(self):
        self.assertIn('const CACHE_NAME="aaramora-support-v5"', WORKER)
        for path in ('"/quiet-space.html"', '"/quiet-space.css"', '"/quiet-space.js"'):
            self.assertIn(path, WORKER)
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("/quiet-space.html", sitemap)


if __name__ == "__main__":
    unittest.main()
