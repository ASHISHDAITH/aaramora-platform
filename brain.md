# AARAMORA — Project Memory

**Last updated:** 11 December 2026  
**Current state:** Static website prototype; chatbot and model integration disabled.

## Cross-page visual refinement · 11 December 2026

- Added an editorial intro surface and balanced two-column activity cards to Gentle Activities, with the common AARAMORA brand mark in its header.
- Polished Quiet Space with an editorial page intro, differentiated sound/puzzle surfaces, consistent two-column puzzle actions, a clearer target-word chip and a non-scoring reflection step-position indicator.
- Widened the reflection input reading measure while keeping human-support and privacy notices visible. The step indicator shows location only, not progress scoring.
- Added matching Tonight-mode surfaces and mobile layout rules; preserved the Sandhya palette, four-step optional reflection, no-score puzzle, no-chatbot boundary and fixed support routes.
- Homepage hero and illustrations were retained; focus-within and keyboard focus feedback were strengthened on its pathway/moment cards.
- Automated checks cover the new structure and responsive/theme styles. GitHub Actions run 48823241607 passed 149 website/content tests, 6 retrieval tests, JavaScript syntax, the approved-only corpus build and catalogue validation. Browser, screen-reader and device QA remain separate release gates.

## Quiet Space puzzle rotation · 11 December 2026

- Replaced the fixed PAUSE board with a ten-word rotating five-letter word game. Each fresh page load selects a random target and generates a new 5×5 board with a randomized connected path.
- Added a distinct New puzzle action that selects a different target word from the current one; Reset clears only the current board selection, while Reveal highlights one valid solution.
- Kept the game keyboard-operable and free of timers, scores, streaks, accounts, play-history storage and analytics.
- Updated mobile actions to a two-column button grid, collapsing to one column on narrow screens; bumped the service-worker cache to v5 so updated assets replace cached files.
- Added regression checks for word-bank variety, path/grid generation, fresh puzzle selection, no play-history persistence and the service-worker version. GitHub Actions run 48648139236 passed 147 website/content tests, 6 retrieval tests, JavaScript syntax, the approved-only corpus build and catalogue validation. Manual browser, keyboard and mobile QA remain open.

## Quiet Space reflection safety and usability polish · 11 December 2026

- Added a human-support note inside the reflection section, outside both the question-step wrapper and review panel, so it remains available at every step and during review.
- The note links to Tele-MANAS 14416 and Emergency 112, says the visitor can leave without finishing, and makes clear that the site is not monitored and cannot contact anyone.
- Reworded privacy copy to say answers remain temporarily in the open page's memory, are not sent to a server or written to browser storage, and may be visible to anyone with screen access until cleared or the page is closed/reloaded.
- Review cards now offer an edit action for each individual answer. Back/Next preserves text; Clear removes all answers, the optional next-step choice and the rendered summary.
- No self-harm keyword detector, risk score, chatbot, storage or network transmission was added. Automated tests cover the support-note location, privacy wording and reflection navigation; human browser and accessibility QA remain separate release gates.

## 1. Mission

AARAMORA is an India-first mental-wellbeing and help-navigation website. It helps visitors understand information, try optional low-pressure activities, prepare for appointments and find real human support. Compete on trust, source quality and handoff to people, not engagement.

## 2. Service boundary

AARAMORA is not therapy, diagnosis, prescribing, telemedicine, emergency dispatch, an AI companion or a crisis service. Kiran is a silent visual character, not a chatbot or person. The public site does not promise clinical outcomes.

## 3. Public support policy

Only these national routes are currently displayed:
- Tele-MANAS: **14416**
- Emergency Response Support System: **112**

Both are recorded in `data/service-links.json` with official source URLs, source-check dates, next review dates and sign-off status. A named human reviewer is still pending. Do not re-add any other or alternate number until a named human reviewer has checked the official source, coverage and current access and signed the exact change.

## 4. Product and design

- The repository is a static HTML/CSS/JavaScript prototype. No npm service, database or backend is required to run the current website.
- Main navigation: Get help now, Understand, Tools and Trust.
- Sandhya visual direction: paper ivory, forest green, restrained sage and turmeric glow.
- Kiran remains a small, silent light motif; the turmeric glow dims into amber in Tonight mode.
- The homepage uses first-party illustrations and versioned local media.
- Browser tools are local-only and do not upload entries.
- The support page has a first-party offline cache after the first online visit.
- The Pune Access Map is a source-checked directory, not a ranking or verified capacity/quality claim.

## 5. Content review

Women's-health and research pages are explicitly drafts. Health content must be excluded from retrieval until a named qualified clinician signs the exact content version and its sources, language, review date and expiry are recorded. Hindi and Marathi support labels remain drafts pending native-speaker and clinician review. Source verification is not clinical sign-off.

## 6. Safety rules

Read `SAFETY.md` before changing content or code. Never invent helpline numbers or clinical facts. Do not include self-harm methods or painful substitutes. Do not diagnose or advise on medicines/doses. Never let relationship reflection become partner surveillance, coercion or a verdict about a partner. Privacy and human handoff take priority over feature completeness.

## 7. Chatbot / RAG — last, not live

The AARAMORA Guide is a future feature, **not implemented and not enabled**. Source-controlled planning files:
- `docs/RAG_CHATBOT_IMPLEMENTATION.md`
- `docs/rag/SYSTEM_PROMPT_V2.md`
- `docs/rag/CRISIS_TEMPLATE_REVIEW_DRAFT.md`
- `docs/rag/PROMPT_REVIEW_CHECKLIST.md`
- `scripts/search_reviewed_corpus.py` provides a local lexical retrieval-only Phase 2 path with citations and abstention; no model calls or network requests.
- `tests/fixtures/crisis-multilingual-301-v1.jsonl` contains 301 synthetic cases across English, Hindi, Marathi and Hinglish; all language/clinical labels remain pending human review.
- `docs/RAG_INGESTION_POLICY.md`
- `data/rag-ingestion-policy.json`
- `data/rag-corpus-manifest.json`

Non-negotiables:
1. Deterministic input safety plus an evaluated multilingual classifier runs before generation; risk accumulates within the current session.
2. Crisis signals skip the LLM and return a fixed clinician-approved message. A prompt token is only a defence-in-depth intercept, not the crisis detector.
3. Output groundedness/safety checks run after any future generation; failure is abstention.
4. Only current, signed, clinician-reviewed, rights-verified passages can enter retrieval.
5. Default-deny ingestion. Do not scrape, mass-download or bypass DRM/paywalls/borrowing; keep restricted sources link-only.
6. No accounts, transcript storage, long-term memory, model calls or analytics by default.
7. A public chatbot requires named clinical/safeguarding/engineering owners, an approved crisis script, privacy/provider review, 300+ multilingual crisis tests, jailbreak/groundedness/abstention tests, a kill switch and incident procedures.
8. The 100 Hinglish cases and 301-case multilingual pack are synthetic fixtures only. CI checks structure, not live model/detector behaviour; clinician, safeguarding and language review remain pending.

The corpus manifest is empty and runtime is disabled. The default corpus builder makes no network or model calls and rejects draft, expired, unsigned or rights-unverified sources.

## 8. Working agreements

- Read `brain.md`, `SAFETY.md` and the relevant feature spec before editing.
- Preserve current user-facing safety restrictions.
- Do not mark clinical, legal, cultural, language or accessibility review complete without named written sign-off.
- Do not send real user mental-health data to external models.
- Update documentation and tests with each product/safety change.
- Deploy only after CI passes and inspect the deployed commit; a newer GitHub main branch does not mean Vercel production is updated.


## 9. Latest verified website release · 24 November 2026

- Main commit `73c49f4182ef6befc37a8b760090acbccec1ebea` is deployed to Vercel production as `dpl_3joScLaijXWdRndiNcBw48itcvJc` (READY); stable alias `aaramora-platform.vercel.app`.
- GitHub content-check run `45391042468` passed: 97 website/content tests, 6 retrieval-only tests and the 49-record catalogue validator.
- Multilingual crisis pack: 301 synthetic structural fixtures (67 English, 67 Hindi, 67 Marathi, 100 Hinglish). No live classifier or LLM execution; all native-language, clinical and safeguarding labels remain pending.
- Pune Access Map: 25 official-page-listed service entries across 10 facilities, not an availability or quality ranking.
- Public crisis routes remain exactly 14416 and 112. Named human sign-off is still pending.
- Last small fixes: wellbeing skip link now targets `#main-content`; homepage Find a person card opens the Pune Access Map; offline support fallback includes Quick Exit.
- Do not claim whole-site screen-reader, 200% zoom, slow-network or Lighthouse sign-off from automated CI. Those checks remain open for the exact production version.


## Navigation and discovery quality pass · 24 November 2026

- Preserved all existing pages, sections, relationship concepts, Reading Library catalogue records, book shelves, quizzes, support routes and media assets. No resource data or original shelves were removed.
- Shared navigation now exposes six destinations: Get help now, Understand, Tools, Relationship Corner, Reading Library and Trust. Added responsive Menu panel, Escape-to-close, outside-click close, aria-expanded updates and current-page indication.
- All 16 menu-bearing pages load the shared `site.js`; legacy relationship/check-in menu handlers that referenced removed IDs were retired while their page-specific interaction code remains.
- Homepage retains four sections and the original choice cards, support content and pathways. It adds two discovery cards for Relationship Corner and Reading Library, including the original AARAMORA reading quote.
- Reading Library has seven media-type filters with live item counts (49 catalogue records; counts overlap because sources may have multiple content types). All nine existing reading sections and all 49 records remain.
- Shared menu, homepage discovery, media filter and preservation tests added at `tests/check_navigation_enhancements.py`.
- Current source commit: `cbba9157547dbad3422ac92304b0cbd0660b8d09`.
- GitHub content-check run `45410412093`: success. 109 main website/content/safety tests, 6 lexical retrieval tests and the 49-record multilingual catalogue validator passed.
- Production has not yet been redeployed with this commit. Keep the previous production alias until the exact commit's Vercel deployment is READY and the served-page smoke checks pass.
- This remains a static information/help-navigation prototype. Human clinician, safeguarding, native-language, cultural/religious and independent assistive-technology reviews remain pending. No whole-site WCAG 2.2 AA certification or live AI model evaluation is claimed.


## CI regression fix · 25 November 2026

- Corrected stale test assertion in `tests/check_navigation_enhancements.py`: `test_relationship_page_has_one_shared_skip_link` previously expected `href="#main"` / `<main id="main">` (the pre-correction values). Updated to `href="#main-content"` / `<main id="main-content">` to match the website code committed in `3c54906`.
- Identified by GitHub Actions run `45471180576`: 110 tests, 1 failure.
- Local Python runtime unavailable; CI will confirm.
- `docs/QA_RESULTS.md` updated.

---

## Tonight-mode CSS overrides for inline-style pages · 24 November 2026

### What changed
- **`site.css`** — 173 lines added after the existing Tonight-mode discovery-card rules. Six new page-specific blocks cover tonight-mode colour overrides for components that live inside inline `<style>` blocks in individual pages:
  - `wellbeing.html`: condition cards, care note, support section, notice, source list.
  - `relationships.html`: quizzes, guides, safety panel, scripts, concept library, practice grid, route finder.
  - `reading-library.html`: catalogue toolbar, filters, record cards, quote card, shelf nav, language coverage, library search, catalogue notice.
  - `check-ins.html`: panels, choices, results, planner, urgent, mini-cards, tracker table.
  - `yoga-and-breath.html`: evidence/practice/safety cards, transcript panels, hero art.
  - `womens-health.html`: womens note, appointment prep, women-cards, claim items, medical boundary, draft status.
  - Shared across pages: footer, topline, support ribbon, draft banner, status pill.
- **`womens-health.html`** — 9 lines added inside the existing inline `<style>` block to give the page's own tonight-mode overrides. These are redundant with the new `site.css` rules but were left in place as a defence-in-depth specificity guarantee (the inline `<style>` block loads before `site.css` on this page).
- **`brain.md`** and **`docs/QA_RESULTS.md`** updated with this release record.

### Validation status
- Python test suite: **not executable in this environment** (python/python3 binaries resolve to Windows Store stubs; no Python runtime installed). The test suite result from the prior release (109 tests, 6 retrieval tests, catalogue validator) remains the last verified baseline.
- CSS diff reviewed manually: all 173 added lines use `body[data-theme="tonight"]` selectors; no existing rules were modified or deleted.
- `womens-health.html` diff reviewed: 9 added lines inside the inline `<style>` block; no existing HTML or CSS rules were removed.
- `permissions.yaml` inspection: file contains a single valid `rules:` key with one `shell` rule and one `fs_read` rule. **No duplicate key found; no edit was made.**

### Open gates (unchanged)
- Python test suite execution on a machine with Python installed.
- Full browser/device visual audit confirming tonight-mode renders correctly on all six pages.
- Named clinician, safeguarding, native-language and accessibility reviews remain pending.

---

## Additive discovery and navigation release · 24 November 2026

- **Production source commit:** `7da5fda5c648ac25477684e9996324e472791385`
- **Vercel production deployment:** `dpl_EwEu3vXSSvSS8J6wQqNEX6JLduxE` · READY
- **Stable alias:** https://aaramora-platform.vercel.app
- **GitHub content-check:** [run 45410648378](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/45410648378) · success
- **Automated checks:** 109 website/content/safety tests passed; 6 local lexical retrieval tests passed; 49-record multilingual catalogue validator passed.
- **Navigation:** six shared destinations on all menu-bearing pages. Mobile menu toggles, Escape closes it, outside clicks close it, expanded state is announced, and the active destination is identified.
- **Homepage:** existing four sections and original pathways remain. Added Relationship Corner and Reading Library discovery cards inside the existing pathways area.
- **Relationship Corner:** 40 concept entries and existing reflection/quiz content retained.
- **Reading Library:** 49 catalogue records and all nine original shelves retained. Format filters expose Book, Video, Audiobook, Audio, Article, Blog and Image counts. Counts overlap because records can have multiple formats.
- **Other public data:** Pune Access Map remains 25 provider/government service entries across 10 facilities. It does not confirm live appointments, eligibility, fees or service quality.
- **Support contacts:** public pages show only Tele-MANAS 14416 and Emergency 112. Named human sign-off remains pending.
- **Privacy/safety:** the site remains static and account-free; personal worksheet content is not sent to AARAMORA servers. RAG approved index remains empty and LLM calls disabled.
- **Live smoke checks:** homepage, Relationship Corner, Reading Library, support, wellbeing, Access Map, Tools, Trust, privacy, women’s-health draft, research draft and community concept pages returned HTTP 200. The catalogue JSON, Pune data, shared JS/CSS, service worker, favicon, manifest, original SVG illustrations and pinned film also returned HTTP 200.
- **Live preservation checks:** 40 relationship concepts; nine original Reading Library shelves; 49 catalogue records; 25 Pune service entries and 10 facilities.
- **Open manual gates:** no fresh whole-site visual browser audit, screen-reader run by a human, 200%/400% zoom session, slow-network/offline device test or Lighthouse report is claimed for this release. Clinician, safeguarding, Hindi/Marathi native-language, cultural/religious and independent assistive-technology reviews remain pending.

This is an additive quality release. No original page, relationship concept, reading-library shelf, catalogue record, support route or media file was intentionally deleted.

## Kiro IDE migration and continuation brief · 24 November 2026

**Primary development environment:** Kiro IDE (vibe-coding workflow).  
**Source of truth:** this Git repository and its reviewed project documentation.  
**Production host:** Vercel, stable alias https://aaramora-platform.vercel.app.  
**Repository:** https://github.com/ASHISHDAITH/aaramora-platform  
**Default branch:** `main`.  
**Migration type:** development-environment handoff only. This is not a framework migration, rewrite, redesign reset or content reset.

### 1. Current baseline to preserve

The latest reported production release is source commit `7da5fda5c648ac25477684e9996324e472791385`, Vercel deployment `dpl_EwEu3vXSSvSS8J6wQqNEX6JLduxE` (READY), with the stable alias above. GitHub content-check run `45410648378` is reported successful.

Preserve all existing source files and content, including:
- The static HTML/CSS/JavaScript architecture and existing routes.
- All six shared navigation destinations: Get help now, Understand, Tools, Relationship Corner, Reading Library and Trust.
- Responsive navigation, Escape handling, outside-click close, `aria-expanded`, active-page indication and Quick Exit.
- The original four homepage sections and pathways, plus the Relationship Corner and Reading Library discovery cards.
- Relationship Corner's 40 concepts, guides, reflection tools, quizzes and safety information.
- Reading Library's 49 catalogue records, all nine original shelves, seven format filters and all source links, rights notes and attribution.
- Pune Access Map's 25 service entries across 10 facilities.
- All illustrations, images, brand-film media, service worker, CSS, JavaScript, manifest, sitemap, tests, scripts, data and research/documentation files.

Counts are preservation baselines, not goals to reduce or replace. Format totals overlap because one catalogue source can carry multiple formats.

### 2. Kiro operating procedure

At the start of each Kiro session:
1. Read `brain.md`, `SAFETY.md`, `README.md`, and `CONTRIBUTING.md`.
2. Read the feature-specific specification, source register, rights note and relevant tests before editing that feature.
3. Inspect `git status`, current branch and latest commit. Do not overwrite or discard uncommitted user work.
4. Inspect the live source files and tests. Treat this memory as project direction, not a substitute for source-code inspection.
5. Write a short implementation plan and identify the exact files expected to change.
6. Make small additive changes. Preserve existing IDs, routes, content, data records, links, attribution and interactions unless a verified defect requires a narrowly scoped correction.
7. Run the relevant focused tests, then the full suite and catalogue/source checks.
8. Review the diff for accidental deletion, weakened safety wording, changed helpline data, removed content, broken links, new third-party calls or exposed private data.
9. Update `brain.md` and relevant feature/QA documentation in the same change.
10. Commit and push only after checking the diff and test output. Never force-push or use destructive Git commands as a shortcut.
11. Vercel production is only updated after a deployment is explicitly triggered and the exact deployed commit is checked. A successful push or GitHub CI run is not proof that production changed.
12. Run live smoke checks on the deployed version before describing it as live.

### 3. Kiro project instructions to maintain

Use this section as the repository-level working contract for Kiro:

- **Enhance, do not replace.** No wholesale rebuild, page deletion, content pruning, route consolidation, framework conversion or visual reset without a separate, explicit user decision.
- **Preserve first.** Before and after each task, verify the counts and presence of the 40 relationship concepts, 49 catalogue records, nine original shelves, 25 Pune service entries and 10 facilities.
- **Static-first.** The current project is a static site. Do not add a backend, database, login, server-side journal, analytics, remote font, model endpoint or third-party runtime dependency merely for convenience.
- **No invented authority.** Do not claim top-1% status, clinical efficacy, WCAG conformance, verified capacity, endorsements, or human review without evidence and named sign-off.
- **Respect project architecture.** Inspect existing shared CSS/JS patterns and test approach before creating abstractions or dependencies.
- **Stay additive and reversible.** Prefer targeted CSS, semantic HTML and small JavaScript changes. Do not replace whole files when a focused patch is sufficient.
- **No silent content changes.** Do not rewrite sacred texts, scripture translations, source titles, clinical content or rights notes without source-specific checks and the required review.
- **No secrets or real disclosures.** Never place API keys, personal journals, health records, real visitor submissions or credentials in source, prompts, logs, screenshots, fixtures or commits.
- **No automatic publishing.** Kiro may prepare and verify a change; production deployment remains a deliberate, separately verified step.

### 4. Safety and public-service invariants

Read `SAFETY.md` before any safety-sensitive change. The site is information and help navigation, not therapy, diagnosis, prescribing, telemedicine, emergency dispatch or an AI companion.

Public national support routes remain exactly:
- Tele-MANAS: **14416**
- Emergency Response Support System: **112**

Do not add or substitute a helpline number without named human review of the official source, current availability, geographic coverage and exact wording, with the change recorded in `data/service-links.json`.

Relationship features must not become partner surveillance, location tracking, coercion, manipulation or a verdict about a person. Respect no-contact and requests for space. Quick Exit must not be described as erasing browser history, network logs or shared-device activity.

The future AARAMORA Guide/RAG remains disabled. The approved retrieval corpus remains empty, and there must be no LLM calls, chatbot UI, transcript storage, accounts or long-term memory unless every release gate in the RAG documents has been met and the user explicitly approves that scope. Never scrape, mass-download, bypass DRM/paywalls/borrowing controls, or ingest restricted sources.

### 5. Commands and verification

The current repo is static and does not require a Node application build to serve locally. A simple local preview is:

```bash
python -m http.server 8000
```

Open `http://localhost:8000`.

The repository's GitHub Actions workflow runs Python unittest discovery:

```bash
python -m unittest discover -s tests -p 'check_*.py' -v
```

Also run the catalogue validator:

```bash
python scripts/check_catalogue.py
```

Run relevant additional checks for service links, library links, retrieval fixtures or inline JavaScript when those areas change. Confirm the commands from the current workflows/scripts before relying on them; do not invent a package manager or build command.

### 6. Open release-quality gates

These remain open unless a dated result and evidence are added:
- Fresh visual review at desktop, tablet and small mobile widths.
- Human NVDA, VoiceOver and TalkBack testing.
- 200% text enlargement and 400% zoom/reflow.
- Slow-network and real-device offline testing.
- Current Lighthouse performance and accessibility reports.
- Qualified clinical, safeguarding, Hindi/Marathi native-language and religious/cultural review.
- Human sign-off on the exact public support-route copy and source register.

Automated tests and Vercel READY status do not close these gates. Do not claim WCAG 2.2 AA certification or clinical approval.

### 7. First Kiro task sequence

1. Open the existing repository folder in Kiro; do not create a new project scaffold.
2. Confirm the checked-out branch and working tree. Make a backup branch before broad multi-file work.
3. Run the existing test suite and catalogue validator before changing anything; record baseline output.
4. Inspect the homepage and shared navigation at desktop, tablet and narrow mobile sizes. Record defects without deleting or simplifying existing content.
5. Continue the open manual quality gates in `docs/review/ACCESSIBILITY_MANUAL_TEST_PLAN.md` and the existing QA documents.
6. Fix issues in small, reviewable batches. Add regression tests for each defect.
7. Verify content-preservation counts and public support routes after every change batch.
8. Update this memory and relevant docs; review the full Git diff.
9. Push to GitHub, verify Actions, and deploy to Vercel only as a deliberate release step.
10. Smoke-test the stable domain and record the exact source commit, deployment ID and results.

### 8. Change log and handoff note

This section records the move to Kiro as the primary coding IDE. It does not assert that Kiro has already opened, indexed, edited, tested or deployed the repository. The next Kiro session must inspect the actual local checkout and current Git state before acting.

**Non-negotiable instruction:** make AARAMORA more polished, coherent, accessible, fast and trustworthy while preserving everything that already exists. Never trade away safety, content, source rights, privacy or working pathways for visual novelty.

## Additive skip-link correction · 24 November 2026

- Verified `relationships.html` had both a legacy `class="skip"` link and the shared `class="skip-link"` link, both targeting the existing `#main` landmark.
- Removed only the redundant legacy link; kept the shared skip link and main landmark unchanged.
- Added a regression assertion in `tests/check_navigation_enhancements.py`.
- This source correction does not claim a human screen-reader or browser test. CI will provide the automated result for the commit.
- No page content, relationship concept, quiz, guide, shelf, catalogue record, service entry, support route or media asset was removed.


## 15. Homepage visual refresh · 10 December 2026

- Homepage visual refresh is being developed on `design/homepage-visual-refresh`, based on the existing static HTML/CSS/JavaScript architecture.
- The old four-card hero choice grid is replaced by a clear editorial headline, two primary links, a quieter About link and the approved user-initiated 16:9 brand film.
- The three first-party pathway illustrations, human-support cards, postpartum urgent note, Relationships and Reading Library discovery cards, Trust Ledger, footer, Quick exit and Tonight mode remain.
- Homepage CSS is scoped under `.home-page`; all other page templates retain their current styling.
- The design references are NHS Every Mind Matters, the Portable/Headspace homepage redesign case study and a 2024 peer-reviewed study of student responses to mental-health clinic websites. Do not copy competitor assets or brand identity.
- No account system, chatbot, analytics, external font service, tracking, backend or data collection was added.
- Automated CI and local/preview visual checks must pass before considering release. Mobile, keyboard, screen-reader, clinical/safeguarding, and language review remain separate checks.


## 16. Homepage relaxation and motivation photos · 10 December 2026

- Two original AI-generated illustrative WebP photos are being added under `assets/home/`: `relaxation.webp` and `encouragement.webp`.
- The relaxation image supports an optional link to `gentle-activities.html`; the encouragement image links to the existing source-linked `reading-library.html`.
- The cards are labelled illustrative, not actual AARAMORA users or service providers. Both images are lazy-loaded and included in the service-worker core cache.
- This is a static content/design addition only. No mental-health claims, accounts, tracking or remote image hosts are added.


## 18. Design-system Task 3 · navigation grouping · 10 December 2026

- The shared header now exposes three direct destinations (Get help now, Understand, Tools) and a fourth More control.
- The More group contains Relationship Corner, Reading Library, Trust, Yoga & Breath, Gentle activities, Research, Community and Access Map.
- Desktop uses a native details/summary dropdown. The mobile hamburger opens a flat secondary-link grid separated by a divider.
- Active-page indication is retained for direct and secondary destinations. Summary exposes `aria-haspopup` and synchronized `aria-expanded`.
- Shared `site.js` closes the panel on outside click, closes the dropdown on Escape and returns focus to its summary; Escape closes the mobile menu and returns focus to the menu button.
- Offline fallback and the standalone research visual report do not have the shared header and were left unchanged.


## 19. Design-system Task 6 · homepage hero art direction · 10 December 2026

- The home hero copy/art grid is now asymmetric 55/45 at 768px and above, stacking below that breakpoint.
- Added a decorative, aria-hidden Kiran glow near the hero film and an aria-hidden radial SVG wash behind it.
- Preserved the existing headline, two primary route destinations, About link, fictional Kiran disclaimer, and approved 16:9 brand film.
- Film controls remain native, with `preload="none"` and no autoplay. The new decoration is inline SVG/CSS and has no external runtime dependency.
- Added day/tonight styling and responsive checks; this is a home-page-scoped change.


## 20. Project-local design skills · 10 December 2026

- Added pinned Agent Skills under `.agents/skills/`: Anthropic `frontend-design` (Apache-2.0) for visual direction and critique; Vercel `web-design-guidelines` for UI quality review with bundled, pinned rules.
- Added `AGENTS.md` and `.kiro/steering/premium-design-workflow.md` so Kiro and compatible coding agents are directed to read the skills before relevant design work.
- The site architecture remains static HTML/CSS/JavaScript. The skills add no site dependencies, frameworks, runtime scripts or external assets.
- AARAMORA's established design and safety principles take precedence: maintain support information, crisis wording, 112 and 14416, the disclaimer, privacy boundaries, reduced motion, no autoplay and no unreviewed clinical claims.
- Source revisions and license notes are recorded in `docs/THIRD_PARTY_SKILLS.md`.


## 21. Design-system Task 7 · wavy homepage section dividers · 11 December 2026

- Added two decorative inline SVG wave dividers on the homepage: between the hero and human-support section, and between human support and the main pathways section.
- The waves bridge the existing section colours rather than introducing new page panels. Each SVG path uses `fill="var(--parchment)"`; its scoped value matches the destination section in Day and Tonight modes.
- Both SVGs carry `aria-hidden="true"` and `focusable="false"`, sit outside the four `<section>` landmarks, and add no headings or interaction.
- Removed the straight border edges that would have crossed the new wave transitions. No support copy, CTA, service route, crisis number, footer disclaimer, image, JavaScript or site architecture was changed.
- No animation is used, so there is no additional motion to manage. Added an automated regression check for the divider count, hidden SVGs, token fills, theme variants and preserved section count.


## 22. Design-system Task 8 · card polish and trust badges · 11 December 2026

- Standardized hover and keyboard-focus lift/shadow states for `.quick-card`, `.pathway`, `.discovery-card` and `.support-card` using the shared `--duration`, `--ease-out` and `--shadow-card-hover` tokens.
- Discovery and support articles respond to focus within, so keyboard focus on their inner links gives a visible card-level cue. Reduced-motion users do not receive the vertical lift.
- Added distinct, low-saturation sage, apricot and lavender tints to the three homepage pathway links, with separate Tonight-mode values.
- Converted the existing “Evidence-aware”, “Culturally considered” and “Privacy-conscious” line into three text-labelled pill badges with inline decorative SVG icons. Existing “No scores or labels”, “Source links shown” and “Review status stated” trust points remain.
- Added regression checks for each tint and theme, badge count/content and decorative SVG attributes, shared card interaction tokens, reduced motion and the existing trust points.
- No route, support wording, crisis number, CTA destination, footer disclaimer, external asset, dependency or JavaScript behaviour was changed.


## 23. Design-system Task 9 · shared footer redesign · 11 December 2026

- Standardized the footer on all 16 active HTML pages as four groups: Help, Explore, About and Legal. The offline fallback remains intentionally standalone.
- Added a decorative top-curve SVG wave that is hidden from assistive technology, with responsive four-column, two-column and single-column layouts.
- Replaced the Women’s health draft destination with a non-linked “Women’s health · In review” badge. The draft content page remains unpublished from footer navigation.
- Replaced the unconfigured mailto problem-report link with “Send feedback” pointing to the privacy page’s contact section. The footer explains that feedback is for the site team, not a helpline.
- The privacy contact section explicitly states that this static prototype has no feedback inbox or online submission form and does not deliver messages. It directs urgent support needs to the existing help page and emergency number.
- Preserved every existing non-feedback footer note and disclaimer verbatim, including the homepage disclaimer, access-map source note, get-help limitations and tools privacy note.
- Added responsive, theme-aware footer styles and regression checks for the four groups, wave accessibility, non-linked review badge, feedback destination and preserved notes.
- No forms, accounts, tracking, mail services, backend routes, new dependencies or external assets were added.


## 24. Agent skills and specialist review layer · 11 December 2026

- Expanded the project-local Agent Skills library to 11 skills. Existing Anthropic Frontend Design and Vercel Web Design Guidelines remain; added accessibility, test-driven development and systematic debugging from MIT-licensed upstream sources with their license files, pinned source revisions and AARAMORA adaptation notes.
- Added six AARAMORA-authored skills: skill authoring/quality, static-site architecture, privacy/security review, wellbeing-content safety, India support-source verification and release QA.
- Added seven project-scoped Codex reviewer profiles for design, accessibility, privacy/security, wellbeing content, source verification, testing and documentation. Profiles are read-only by instruction and inherit parent permissions.
- Researched and recorded 50 related skills, agent, accessibility, testing and framework repositories in `docs/AGENT_SKILLS_RESEARCH.md`. The ranking is by AARAMORA project fit, not GitHub stars. Reference-only items are not installed or endorsed.
- Added `.agents/README.md`, agent governance instructions, upstream license/provenance records and regression tests for Agent Skills metadata, Codex agent profiles and the 50-entry catalogue.
- No global install, package dependency, browser binary, MCP server, agent runtime, API, database, tracking, account or site runtime change was added. Existing static HTML/CSS/JavaScript and wellbeing privacy boundaries remain in force.


## 25. Wellbeing and relationship skills and reviewer layer · 11 December 2026

- Added seven original AARAMORA skills for self-compassion/self-care, trauma-informed content, healthy relationships and communication, autonomy-supportive motivation, emotional-regulation education, grief/loss content and peer support/human connection.
- Added seven project-scoped, read-only Codex reviewer profiles for those content areas. They inherit parent permissions and do not act as clinicians, counsellors, crisis responders or legal reviewers.
- Added docs/WELLBEING_SKILLS_RESEARCH.md with 50 ranked GitHub repository candidates selected by AARAMORA project fit. It explicitly distinguishes discovered candidates from fully audited resources and records why potentially useful upstream skills were not copied.
- Source framing references WHO's Doing What Matters in Times of Stress (2020), WHO psychological self-help implementation manual (2026), WHO Psychological First Aid, SAMHSA trauma-informed principles, UK Government trauma-informed practice guidance and NHS grief information.
- No external therapy/relationship skill pack was copied or bulk-installed. Several inspected repositories instruct agents to act as counsellors, include optional memory/database/network features, have internal-use-only or unclear licensing, or contain region-specific crisis details. Those remain reference-only.
- Added scripts/Test-AgentResources.ps1 so a Windows PowerShell 5.1 environment can validate skills, agent profiles and the 50-entry catalogue without Python. The existing Python unit test remains in CI.
- No website runtime, route, content, storage, API, account, tracker, chatbot, MCP server, package or backend was added. Tele-MANAS 14416 and emergency 112 remain unchanged.


## 26. Quiet Space and final interaction polish · 11 December 2026

- Added quiet-space.html as an optional, browser-only page reachable from Tools and Gentle Activities.
- Added an original musical soundscape synthesized locally through Web Audio after an explicit user action. Start, pause, stop and volume controls are available; no autoplay, audio URL, recording, external music asset or media API is used.
- Avoided unsupported "brain relief" and healing-frequency claims. The page explains that binaural-beat evidence is mixed and links to the 2023 and 2025 systematic reviews. WHO's public stress guide is linked as a separate resource.
- Added a five-letter PAUSE word puzzle with keyboard-operable buttons, accessible labels, no timer, no points, and reveal/reset controls.
- Added a four-step guided reflection worksheet with optional answers, back/edit/reset controls and a clear privacy note. The notes remain in the open page only and are not sent or stored.
- Did not add a free-form chatbot, AI model, therapist persona, diagnosis, crisis automation, server, database, API, account, tracking or new wellbeing-data persistence.
- Added quiet-space-experience and guided-reflection-and-puzzle skills with quiet-space-reviewer and reflection-safety-reviewer profiles.
- Added docs/QUIET_SPACE_DECISIONS.md and a supplementary audio/puzzle discovery section in docs/WELLBEING_SKILLS_RESEARCH.md. GitHub search matches are labelled leads, not endorsements or audits. No upstream audio, puzzle or therapy code was copied.
- Bumped the service-worker cache to v4 and precached the Quiet Space page, CSS and JavaScript for offline use after installation.
- Added tests/check_quiet_space.py and extended tests/check_agent_resources.py. Automated tests do not replace real-browser, audio, assistive-technology, clinical, safeguarding or security review.

## Relationship Corner Tonight mode · 11 December 2026

- Completed the next accessibility/theme item from the AARAMORA project assessment: the page already had the shared Tonight mode toggle, but its bespoke inline stylesheet had no dark-mode treatment for its page-specific components.
- Added a page-scoped Tonight palette for the safety notice, form labels/selects, route selector, quiz panels and results, guide cards/details, communication script, support cards, concept search/library, relationship-practice panels, footer and skip-link/focus states.
- Added dark native form-control colour-scheme and a brighter visible keyboard-focus outline. The shared header toggle and the light-theme rendering are retained.
- Added a regression test covering the toggle, base theme variables, major page-specific surfaces and form/focus treatment.
- GitHub Actions run 48835741435 passed 150 website/content tests, 6 retrieval tests, Quiet Space JavaScript syntax, the empty approved-only retrieval-index build and catalogue validation. Actual browser contrast, keyboard and screen-reader review remains a manual release gate.

## 27. Whole-site browser accessibility regression gate · 12 December 2026

- Added scripts/a11y-browser-audit.cjs using pinned Playwright 1.66.0 and axe-core 4.14.1. These package versions were checked against the current npm release listings on 12 December 2026.
- Added Chromium CI coverage for 18 static routes. The harness scans WCAG 2.0/2.1/2.2 A/AA tags in Day mode and Tonight mode where the page exposes its theme toggle.
- The harness checks page title/lang/main/skip-link targets, reduced-motion scroll behavior, same-origin HTTP errors and uncaught page exceptions; it exercises the shared mobile menu with Escape and focus return; and measures document overflow at 1280, 768, 390, 360 and 320 CSS px.
- Added a Python guard test for route coverage and CI wiring. The GitHub Actions workflow installs pinned browser tools, installs Chromium, serves the static site locally, runs the browser audit and uploads a JSON report.
- This is automated browser/axe coverage only. NVDA, VoiceOver, TalkBack, forced-colours evaluation, real-device review, human zoom review, native-language pronunciation and clinical/cultural approvals remain separate gates. A passing axe run is not WCAG certification.
- GitHub Actions run [48987382656](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/48987382656) passed on 12 December 2026: 18 routes, 35 axe scans and **zero axe violations**. The report includes 47 axe incomplete/manual review items; these are not violations and need human judgement. The run also passed 13/13 page-interaction checks: Reading Library format/search/language/reset flows, Relationship Corner safety-form/route-guide flows, Quiet Space new-word/hint/keyboard/reveal/reset flows, and Tools theme-toggle synchronization/persistence. Responsive widths checked: 1280, 768, 390, 360 and 320 CSS px. The same workflow passed 156 website/content tests, 6 retrieval tests, Quiet Space JavaScript syntax, the empty approved-only retrieval-index build, local lexical retrieval and catalogue validation.
- This automated run is not WCAG certification and does not replace NVDA, VoiceOver, TalkBack, forced-colours, real-device or human 200%/400% zoom tests. Native-language, cultural and clinical approvals remain separate gates.
