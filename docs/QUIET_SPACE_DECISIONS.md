# Quiet Space: product, evidence and privacy decisions

**Date:** 11 December 2026  
**Status:** Implemented in the static feature branch; GitHub Actions CI passed on 11 December 2026 (run 48648139236); manual browser and accessibility review pending.

## Product decision

Quiet Space is an optional page within AARAMORA. It contains three separate activities:

1. An original ambient musical loop synthesized in the visitor's browser after an explicit Start action. Controls provide pause, stop and volume.
2. A rotating five-letter word puzzle with ten curated target words, a fresh random letter grid on each page load, a New puzzle control, and separate reveal/reset actions. Letter buttons are keyboard-operable; there is no timer, score, streak or saved play history.
3. A four-step guided reflection worksheet. Notes stay in the current page's memory, are not sent or saved, and can be cleared.

The activities can be skipped. The site does not evaluate whether a visitor is calm, healthy, safe or ready to act.

## Visual hierarchy and interaction polish · 11 December 2026

Quiet Space uses an editorial page-intro surface, differentiated sound and puzzle panels, a balanced two-column puzzle action group, and a small step-position indicator for the reflection worksheet. The indicator communicates location only; it is not a score, streak or completion reward. The reflection support and privacy notes remain visible before the optional questions, and no health or crisis wording was changed.

The reflection field has a wider reading measure and stronger focus/contrast treatment. The sound and puzzle controls remain user-started and keyboard-operable. Tonight mode receives matching surfaces and progress colours; reduced-motion preferences remain respected. GitHub Actions run 48823241607 passed 149 website/content tests, 6 retrieval tests, Quiet Space JavaScript syntax, the approved-only corpus build and catalogue validation. Manual browser, screen-reader and device review remain open.

## Changing word puzzle

The Quiet Space word game selects one of ten curated five-letter words at random on each fresh page load. The letter board is also generated afresh: a randomized, connected five-cell path receives the target letters, and the remaining cells receive distractor letters. The path generator allows horizontal, vertical and diagonal neighbours and never repeats a cell. The New puzzle button selects a different target word from the current one and generates a new board. Reset puzzle clears only the current selection; Reveal highlights one valid path.

No puzzle history, completion state, points, streaks, time limit, account, analytics or persistent storage is used. Because no play history is stored, the site does not promise to remember or compare puzzles across visits. The randomized selection is for variety, not a measure of skill or wellbeing.

## Audio evidence and claims

The audio is ordinary optional music, not a claimed brainwave intervention. It is not labelled 432 Hz, 528 Hz, alpha, theta or delta, and no healing or treatment effect is promised.

Research reviewed:

- Elnazer, H. Y. (2026), *Music and binaural beat interventions for young adults: A systematic review of effects on anxiety, sleep, and cognition*, Acta Neuropsychiatrica, 38(e15). The review screened 122 abstracts and included 10 trials involving young adults (19–24). It reported possible small-to-moderate benefits in some outcomes, but emphasized heterogeneity, small sample sizes and limits to certainty. It does not establish a universal frequency, listening schedule or treatment for an individual. https://doi.org/10.1017/neu.2026.10057
- Platt, J. & Hammond, L. (2025), *Is non-clinical, personal use of binaural beats audio an effective stress-management strategy? A systematic review of randomised control trials*, Advances in Mental Health, 23(2), 258-286. The review included 12 studies and reported equivocal results, methodological heterogeneity and no established optimum frequency or schedule. https://www.tandfonline.com/doi/full/10.1080/18387357.2024.2374759
- Ingendoh et al. (2023), *Binaural beats to entrain the brain? A systematic review of the effects of binaural beat stimulation on brain oscillatory activity*. Fourteen studies were reviewed: five supported the entrainment hypothesis, eight contradicted it and one reported mixed results. The review concluded that evidence was inconsistent and methods heterogeneous. https://pubmed.ncbi.nlm.nih.gov/37205669/
- Calamassi & Pomponi (2019), *Music Tuned to 440 Hz Versus 432 Hz and the Health Effects: A Double-blind Cross-over Pilot Study*. This small pilot involved 33 volunteers; the authors themselves called for larger randomized trials. It does not establish a "healing frequency". https://pubmed.ncbi.nlm.nih.gov/31031095/

These findings do not show that a particular consumer tone is a treatment for anxiety, trauma, insomnia, depression or brain injury. AARAMORA does not offer binaural beats as therapy.

The locally synthesized loop uses a short chord-and-melody sequence. The note frequencies are musical parameters only, not prescribed brain frequencies. No external song, sample, audio URL, stock music or third-party recording is used.

## Public source

WHO's *Doing What Matters in Times of Stress: An Illustrated Guide* (29 April 2020) is a public stress-management guide with accompanying audio exercises. AARAMORA links to the WHO publication rather than copying its text or audio. https://www.who.int/publications/i/item/9789240003927

WHO's 2026 implementation manual discusses structured guided and unguided psychological self-help interventions. It is service/programme implementation guidance, not approval for AARAMORA to become an AI counsellor or deliver a clinical programme. https://www.who.int/publications/i/item/9789240120785

## Why no chatbot

AARAMORA remains a static information and human-support navigation prototype. A chatbot that invites unrestricted mental-health disclosure and promises tailored solutions would require a different product, privacy, clinical, safeguarding, crisis-response and operating model. That is not being added to this release.

Instead, the private guided reflection gives the visitor neutral prompts to organize one concern, distinguish known facts from uncertainty, consider what may be influenced, and identify possible human or practical support. It does not generate a diagnosis, interpret the user's answers, or choose a solution for them.

## Privacy and safety contract

- No account, model, API, backend, remote form, analytics, tracker, database or AI companion is added.
- No reflection answer is written to localStorage, sessionStorage, IndexedDB, cookies or network requests.
- No human or service receives the notes. The visitor can clear them or close the page.
- Audio is off by default and begins only after a user click. Pause, stop and volume are available.
- Puzzle completion is optional; no score, leaderboard, streak, countdown or penalty exists.
- Tele-MANAS 14416 and Emergency 112 remain visible. Urgent help is never gated by completion of a tool.
- No diagnosis, medication advice, clinical triage, promise of recovery or frequency-based health claim is made.

## Reflection privacy and human-support presentation

The reflection section keeps a human-support note outside the step and review containers so it remains present during every question and while answers are reviewed. It links to Tele-MANAS 14416 for mental-health support and 112 for immediate danger, states that the visitor can leave without completing the worksheet, and explains that the page is not monitored and cannot contact anyone on the visitor's behalf. It is general guidance, not a risk detector or a substitute for a real-time response.

The privacy copy describes the actual client-side behavior: answers remain temporarily in the open page's memory, are not sent to a server or written to browser storage, and remain visible on the screen until cleared or the page is closed/reloaded. It warns that another person with screen access may see them. No keyword classifier or automatic risk label is added.

Each review card provides an answer-specific edit control. Returning to a step preserves its text; the clear action removes all four answers, the optional next-step choice and the rendered summary. The review uses text nodes rather than interpreting user-entered content as HTML.

## QA and release gates

The static regression suite checks Quiet Space controls, support links, privacy, reflection editing and clearing, puzzle generation, no-chatbot boundaries and the service-worker cache. The Chromium browser suite in `tests/browser_smoke.py` exercises actual DOM layout and interactions on desktop, 390px and 360px viewports; it checks homepage and Gentle Activities layouts, mobile navigation, the word puzzle, the reflection flow, Tonight mode, reduced motion, focus, no overflow, no unexpected fixed widget, no iframe/remote JavaScript and no POST requests. It uses synthetic test notes only and blocks external requests.

The browser workflow also runs pinned axe-core 4.14.1 against the homepage day/night states, Quiet Space day/night states and Gentle Activities day/night states at 390px and 360px, with WCAG 2.0/2.1/2.2 A/AA and best-practice tags. Its desktop/mobile/theme screenshots are uploaded to a seven-day Actions artifact. See `docs/BROWSER_QA.md` for scope, local reproduction and limitations. GitHub Actions run 48833022504 passed 149 website/content tests, 6 retrieval tests, JavaScript syntax validation and all 4 Chromium browser-test methods with axe scans. The screenshot artifact is available from that run until 18 December 2026.

Automated browser and axe checks do not certify WCAG conformance or replace testing in Edge with extensions enabled, Firefox, Safari/WebKit, iOS/Android, screen readers, audio playback at real listening volume, service-worker offline behavior, or clinical and safeguarding review.
