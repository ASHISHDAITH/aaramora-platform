# AARAMORA — Project Memory

**Last updated:** 13 December 2026  
**Current state:** Static website prototype; chatbot and model integration disabled.

## Homepage: emotional safety enhancements · 13 December 2026

Added three small copy and layout additions to `index.html` without removing anything.

**What was added:**

1. **Hero trust nudge** (`.hero-trust-nudge`) — a single sentence below the two hero CTAs: "No account needed. Nothing you write here is saved or sent anywhere." Addresses privacy anxiety at the first moment of arrival. 82px font, muted green, max-width 460px so it doesn't overpower the CTAs.

2. **Support section copy** — enhanced the sub-heading from "These government services are separate from AARAMORA" to "These are government services staffed by real people. AARAMORA cannot receive alerts or dispatch help — these numbers connect you directly." Makes the human reality of 14416 and 112 clearer without changing the information.

3. **Done for today note** (`.done-today`) — added at the bottom of the pathways section, inside a `role="note"` div: "Done for today? That is completely fine. You can come back whenever it feels right — or not at all. If you need someone to talk to now, find support here." Directly implements the strategy report recommendation to celebrate visitors who leave rather than pressuring continued engagement.

**CSS added:** `.hero-trust-nudge` and `.done-today` with tonight-mode overrides. Both scoped to `.home-page`.

**Files changed:** `index.html`, `site.css`.  
**Tests:** 34 enhancement checks, 83 + 64 + 18 existing checks — all pass, 0 failures.  
**Central product principle applied:** A person should never feel they have another task to complete, that something is wrong with them, or that they must keep using the site to get better.

## Homepage: A Map of Small Steps · 13 December 2026

Replaced the three-card `.pathway-grid` on `index.html` with a distinctive asymmetric journey layout (`.steps-journey`).

**What changed:**
- `.pathway-grid` and three `.pathway` anchor elements removed from `index.html`.
- New `.steps-journey` element with three `.step-path` anchors replaces them. Each has a step number, inline SVG illustration (no external asset dependency), label, description and call-to-action text.
- Destinations unchanged: `wellbeing.html`, `tools.html`, `access-map.html`.
- All existing copy preserved; new editorial heading "There is no single right place to begin." replaces "Where would you like to begin?".
- Eyebrow updated from "Choose what feels useful" to "A map of small steps".

**Visual direction:**
- Asymmetric stepped layout: each pathway shifts 32px further right at desktop (0 / 32px / 64px), creating a journey feeling rather than a grid.
- Thin vertical contour line in the left margin connects the three steps.
- Each step has its own inline SVG illustration: layered pages (Understand), botanical bloom (Try something small), two figures with a meeting-point glow (Find a person).
- Warm sage/ivory illustration backgrounds, forest green text, ochre accent.
- Hover: subtle background tint + 2px lift on illustration block.
- Tonight mode: dark forest palette throughout.
- Mobile: asymmetry collapses to a clean vertical sequence; illustration hidden at 400px and below to preserve readability.
- `prefers-reduced-motion`: all transitions disabled.

**Files changed:** `index.html`, `site.css`.

**Tests after this change:** 83 + 64 + 18 + 17 = 182 checks, 0 failures.

**Release status:** merged into `main` through PR #27 (merge commit `9a7d8b1`). Published to production at `https://aaramora-platform.vercel.app` by Vercel deployment `dpl_99qJf9qVyrzBKPBjfFANP44HPUas` (READY). Live homepage smoke check confirms the `.steps-journey` markup and new heading; the old `.pathway-grid` is absent. The shared stylesheet, site script, Get Help page, Access Map page, and both homepage photo assets returned HTTP 200.



Merged from branch `feat/homepage-map-of-small-steps`; production is serving merge commit `9a7d8b1`.

### What was implemented

**Task 11 — Breadcrumb navigation** (all 17 non-index HTML pages)  
Added `<nav aria-label="Breadcrumb">` with `<ol>` structure immediately after the opening `<main>` tag on every non-index page. The last item carries `aria-current="page"`. Pages using the shared `page-main wrap` class inject the breadcrumb inside that element. Pages with inline-style layouts (relationships, check-ins, reading-library, yoga-and-breath, wellbeing) use a `.breadcrumb.wrap` class so the breadcrumb inherits the page's horizontal padding. The homepage (`index.html`) deliberately has no breadcrumb.

**Task 13 — Back to calm links** (5 deep pages)  
Added `<a class="back-calm">← Back to home</a>` immediately after the breadcrumb on `yoga-and-breath.html`, `womens-health.html`, `research.html`, `community.html`, and `gentle-activities.html`. The link targets `index.html` (the confirmed calm destination). The link does not replace or obscure the support ribbon, quick exit, or any crisis route.

**Task 12 — access-map.js robustness**  
- Fixed hardcoded count `"of 25 source-listed services"` → now uses `data.services.length` (derived from dataset).  
- Fixed mojibake separator: original file stored `┬╖` (double-encoded UTF-8 middot); replaced with Unicode escape `\u00b7`.  
- Added null-safety guards on all field accesses (`f.name||""`, `.filter(Boolean)`, optional `officialSourceUrl`/`mapUrl` checks).  
- All text set through `textContent` — no HTML injection path.  
- External links retain `rel="noopener noreferrer"`.  
- 14416/112 fallback message preserved in catch block.  
- No cost or language filters added — dataset contains no verified cost or language fields.

**Task 14 — Tonight mode CSS** (site.css)  
Added tonight-mode token overrides for `.breadcrumb` and `.back-calm` elements. These use the existing token variables and confirmed tonight palette (`#9DBDAE` for muted links, `#E8E2D6` for active text). `prefers-reduced-motion` respects the existing site pattern.

**Task 15 — Documentation**  
Updated `brain.md` and `docs/DESIGN_SYSTEM.md`. Created `.gitignore` to protect `.env.local`, `.vercel/`, `design-system-original.patch` and common scratch files.

**Task 10 — Language selector**  
No change made. The existing `id="support-language"` selector on `get-help.html` is the only language-switching element and is correctly scoped to the support page. The dataset does not support site-wide language switching. No fake site-wide switcher was added.

### Pages changed
`about.html`, `access-map.html`, `check-ins.html`, `community.html`, `gentle-activities.html`, `get-help.html`, `offline.html`, `privacy.html`, `reading-library.html`, `relationships.html`, `research.html`, `tools.html`, `trust.html`, `wellbeing.html`, `womens-health.html`, `yoga-and-breath.html`, `site.css`, `access-map.js`, `.gitignore` (new).

### Tests run
- `node --check site.js` → exit 0  
- `node --check access-map.js` → exit 0  
- 83 feature acceptance checks (`run-checks.js`) → 83 PASS, 0 FAIL  
- 64 HTML/JSON integrity checks (`node-validate.js`) → 64 PASS, 0 FAIL  
- Python test suite: not run — no Python runtime on this machine. Must run in GitHub Actions.

### Remaining review requirements
- Python test suite (CI/GitHub Actions): `tests/check_access_map.py`, `check_navigation_enhancements.py`, etc.
- Full WCAG 2.2 AA contrast audit: breadcrumb and back-calm colours pass token-level design intent; numeric contrast ratios require browser or dedicated tooling.
- Screen-reader and keyboard testing: not done in this session — requires human QA.
- Hindi/Marathi native-speaker review of `get-help.html` draft translations: **not complete**.
- Women's health, research clinical sign-off: **not complete** — pages remain noindex draft.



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

The latest confirmed production deployment before PR #29 is source commit `9a7d8b1` (Vercel deployment `dpl_99qJf9qVyrzBKPBjfFANP44HPUas`, READY) on the stable alias above. PR #29 is merged to main at `27062f8`; the newer calm-first changes were previewed, but no production deployment of `27062f8` is recorded.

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


## 17. Homepage photo visibility adjustment · 10 December 2026

- The relaxation and encouragement photo cards were moved from below the “A smaller first step” links to directly below the main pathways introduction, before the three primary illustrated route cards.
- Cards are compact horizontal image-and-copy layouts on desktop/tablet and become stacked image cards on narrow mobile.
- Existing primary routes, help information and all secondary sections remain. The adjustment changes presentation order only.


## Homepage redesign CI regression follow-up · 13 December 2026

- GitHub Actions run 992 on merge commit `9a7d8b1` executed 115 Python tests and reported 2 failures plus 1 error in `tests/check_homepage_redesign.py`.
- Root cause was stale test expectations for the superseded `.pathway-grid`, the previous heading, and three external illustration image paths. The merged homepage intentionally uses `.steps-journey`, the heading `There is no single right place to begin.`, and three inline SVG illustrations.
- PR #28 updates the regression tests to verify the live structure, the order of homepage photo cards, inline illustrations, and the preserved `wellbeing.html`, `tools.html`, and `access-map.html` destinations.
- GitHub Actions run 998 for PR #28 completed successfully: website content and safety checks, approved-only retrieval-index build, local lexical retrieval checks, and reading-library catalogue validation all passed.
- PR #28 was merged to main at `36312e6`; its test-only correction did not require a production redeployment.
- Visual browser review at desktop/tablet/mobile, keyboard-only checks, and manual screen-reader/zoom review remain separate open quality gates. Do not claim WCAG 2.2 AA certification.


## Calm-first visitor experience · 13 December 2026

A focused first-visit improvement was prepared on `feat/calm-first-visit-experience`.

- The homepage exposes the existing approved national human-support routes in a top support ribbon before the sticky header: Tele-MANAS 14416 and Emergency 112. The existing help section and service details remain in place.
- The primary three-pathway journey now appears immediately after its heading. Optional pause/encouragement photo cards have moved below those primary choices, reducing competition at the first decision point without removing content.
- The pathway introduction explicitly states: "Every option is optional. No account is needed."
- The optional pause heading and description use direct language and make skipping clear.
- Day/Tonight appearance choice is remembered on the visitor's device under the non-personal local-storage key `aaramora-theme`. Only `day` or `tonight` is stored. Form entries, safety-plan text, appointment notes and relationship reflections remain unpersisted and are never written to this preference.
- Privacy and Trust pages disclose the appearance preference. The shared static architecture, existing routes, crisis wording, content, images, and no-account model remain.
- Tests were updated to verify support-route placement, primary-choice order, optionality, and the narrow theme-preference storage boundary.
- This branch is for review. Do not deploy until CI and visual checks pass. Manual desktop/mobile, keyboard, screen-reader and zoom reviews remain separate and are not claimed.


## Crisis information and editorial clarity pass · 13 December 2026

Working branch: fix/crisis-copy-and-editorial-cleanup, based on main at 27062f8.

- Tele-MANAS 14416 official DGHS and Tele-MANAS service pages were checked on 13 December 2026. Public support copy states that the service is free, available 24×7 and described as available in 20 Indian languages. It is national tele-mental-health support, not a dedicated suicide-only line. Named human review remains pending.
- ERSS 112 remains source-checked 24 November 2026; its check date was not advanced without a new verification.
- The Get Help page gives a direct 14416 route for mental-health support and a direct 112 route for immediate danger. The Understand page links to Get Help.
- The proposed direct suicide/self-harm paragraph is stored only in docs/CONTENT_GOVERNANCE.md as a draft. It is not public copy. A named qualified clinician and safeguarding reviewer must approve the exact wording before publication.
- The 10 main Understand guides now use native collapsed-by-default details accordions with a source link, author and explicit pending clinical-review line.
- The nine Relationship Corner guides now use native accordions with pending clinical and safeguarding review lines. The 40 glossary terms were already native details accordions and remain intact.
- The Relationships public page no longer includes 181. Only the approved national routes, 14416 and 112, remain.
- Public implementation notes were removed or rewritten: About file paths/manifest note, Yoga internal rubric note, homepage relocation notes on Research and Women's Health, and the Reading Library future-build tools panel. General AI-ingestion and rights restrictions remain in project documentation and item-specific source notices.
- Source wording uses Source checked [date]. Empty mailto links were replaced by a visible notice because no monitored feedback email address has been provided. Do not invent a public contact address.
- The codebase remains a static multi-page HTML/CSS/JavaScript site. There is no src/partials folder or build.mjs; no new template compiler or build system was introduced.
- PR/CI, visual review at desktop/tablet/mobile, keyboard testing, screen-reader/zoom review and production deployment remain pending for this branch.


## Site accessibility and navigation continuation · 13 December 2026

- Branch: `feat/a-a-2026-shared-accessibility-and-safety`, based on the PR #30 merge commit.
- Confirmed repository architecture remains root-level static HTML/CSS/JavaScript. The proposed `src/partials/` + `build.mjs` system was not in the checked repository snapshot; this branch does not create a competing `dist/` output tree.
- Added canonical URLs and extensionless internal links for the primary public routes; updated the public sitemap and added Vercel clean-URL/security headers.
- Updated Privacy to explain the single `aaramora-theme` local-storage preference and to distinguish browser-only tool content from technical logs a hosting provider may process. DPDP wording is cautious and is not a compliance certification.
- Added Trust Ledger page review rows with author/reviewer/date placeholders, a changelog and explicit placeholders for the feedback address and public project attribution.
- Expanded the planned-topic list on Understand without publishing clinical copy for substance use, bipolar conditions/psychosis, eating concerns or ADHD.
- Updated Access Map schema with blank optional phone, OPD hours, cost and languages fields; front-end renders those fields only when a source-verified value exists. Added a “Call before you go” note.
- Added the Safety Plan “what matters to me / reasons to stay safe” field, local copy and .txt download actions, plus a confirmation before clearing.
- Added a Gentle Activities five-minute timer, optional 5-4-3-2-1 grounding prompt and an unsaved thought field.
- Updated service-worker cache key to `aaramora-support-v4`; added the clean `/get-help` and `/tools` routes to the offline core cache.
- Added `vercel.json`, `404.html`, a public-only `sitemap.xml`, `scripts/check-site.mjs`, a GitHub Actions workflow and `docs/ACCESSIBILITY_TEST_PLAN.md`.
- Human release gates remain: confirm `[FEEDBACK_EMAIL_PENDING_CONFIRMATION]` and `[FOUNDER_OR_TEAM_NAME_PENDING_CONFIRMATION]`; assign named clinical and safeguarding reviewers; review any suicide/self-harm public copy; complete manual 320px/1280px, keyboard, screen-reader, contrast and production CSP testing.
- Still pending from the longer brief: actual shared partial/build migration, splitting Relationships into independently maintained pages, extracting Faith and Wisdom to its own page, reordering Yoga sections, and confirming the full font assets/licences. Do not report these as done.


## Faith and Wisdom and Yoga order follow-up · 13 December 2026

- Added `faith-and-wisdom.html`; sacred-text shelves are now separate from Reading Library. Main Reading Library links to the new route. Its public sitemap entry and Node invariant test are included.
- Reordered Yoga and Breath with Safety first, then optional practices and draft transcripts/audio information, then collapsed evidence disclosures. Four evidence cards now use native `details` elements.
- Clinical, safeguarding, qualified yoga-professional and native-language review remain pending. No reviewer names or approvals have been invented.


## All-page crisis support and CI check continuation · 13 December 2026

- Clickable 14416 and 112 links were added to About, Trust, Privacy, Research, Community and Offline after the all-page scan found text-only routes.
- The Node site checker now includes all three noindex draft pages and separately audits `404.html` and `offline.html`.
- Latest checked head: `cda7b547cbd63a0303e73e1c626c269521cbfc22`; content/safety CI passed (122 tests), retrieval CI passed (6 tests), site invariant workflow passed.
- These CI results do not mean visual, browser, screen-reader, clinical, safeguarding or production deployment checks are complete.


## Relationships split and PR conflict resolution · 14 December 2026

- Rebased the site-completion work on the current `main` after PR #32 was merged. Kept newer main versions of shared safety, privacy, provider-data, homepage, offline and security files instead of replacing them with older branch snapshots.
- Split Relationship Corner into Safety First (`relationships.html`), Reflections (`relationship-reflections.html`) and the searchable Glossary (`relationship-glossary.html`). All 40 glossary terms and nine relationship guides remain present with pending review status.
- Added first-party relationship and Reading Library scripts, a Start Here list, and source/review links.
- Added the missing review notes, Trust Ledger entries, sitemap routes, public-site invariant checker and CI integration.
- Merged non-conflicting CSS additions into the current main stylesheet; retained current main rules where selectors already existed.
- This is a review-branch change only. Clinical, safeguarding, browser, screen-reader and human review remain pending. No production deployment is claimed.


## Homepage photo-led pathway refinement · 14 December 2026

- Replaced the three inline pathway SVGs with local photo-style WebP imagery for Understand, Try something small and Find a person. Images remain decorative (`alt=""`) because each destination already has a visible text label and explanation.
- Kept all three images first-party and added them to the service-worker app shell. Cache namespace bumped to `aaramora-support-v6`.
- Repositioned the existing Optional Pause photo subjects independently: relaxation focuses toward the right side of its source image; encouragement focuses toward the left. The original photo files are unchanged.
- The small-screen pathway layout retains the images down to 320px instead of hiding them.
- New pathway images are AI-generated photo-style illustrations, not documentary photographs and not actual AARAMORA users, clinicians or service providers. See `docs/IMAGE_CREDITS.md`.
- Updated homepage regression tests to assert the three local assets, lazy loading, decorative alt text, offline caching and lower-card focal classes.


## Reading Library editorial redesign · 14 December 2026

### Locked decisions
- Visual identity: editorial literary journal; catalogue density: balanced; hero direction: literary.
- AARAMORA palette: warm paper #F6F3EB, deep ink #203C34, forest #20483D, soft sage #E8EEE6, parchment #F7F0E4, quiet border #D9E1D8 and keyboard focus #1E5E91.
- Georgia serif for hero, section and resource titles; system sans-serif for body, metadata and controls. No remote font dependency.
- Content width 1200px; catalogue grid 3 columns desktop, 2 tablet, 1 mobile; curated shelves 2 columns desktop/tablet and 1 mobile; filters 3/2/1 columns by breakpoint.

### Preservation baseline verified on main before implementation
- `data/library.json`: 49 records with all existing record IDs unchanged; four language groups; seven content types (book, video, audiobook, audio, article, blog, image).
- Main Reading Library retains the original catalogue and six non-faith shelf/content sections; scripture and Faith & Wisdom remain on the separate `faith-and-wisdom.html` page. Existing anchor IDs and navigation destinations are preserved.
- Existing page-level source, licence, rights, accessibility, provenance, editorial-review and verification details remain in place. The JSON catalogue and `js/reading-library.js` filter/render logic are not modified by the visual pass.
- Original hero image remains `assets/reading-library-book-still-life.webp`; shared navigation, support ribbon, Quick Exit, Tonight Mode and service-worker architecture remain.

### Implementation
- Branch: `feat/reading-library-editorial-redesign`, created from the post-homepage-merge main commit.
- Replaced the conflicting/duplicated inline page CSS with one consolidated page-scoped design system and explicit responsive grid rules.
- No catalogue data, record IDs, record metadata, source URLs, rights text, original shelf IDs, support routes or runtime dependencies changed.

### QA and remaining gates
- Automated repository CI and catalogue validator must run against the branch before merge.
- Visual comparison is still required at desktop, tablet, 600/390/360/320 CSS px, plus Day and Tonight modes.
- Human keyboard, screen-reader, forced-colour, zoom, native-language, cultural/religious, clinical and safeguarding reviews remain separate gates. No WCAG certification or clinical approval is implied.
- No production deployment is included in this branch.


## Reading Library editorial redesign — merged and production verified · 14 December 2026

- PR #39 merged into `main`; merge commit: `8e589be1f238dacd1f5cd24b113791400af77550`.
- GitHub Actions: all four push/pull_request runs for the site invariant and content-check workflows passed on the PR head.
- Vercel production deployment: `dpl_HFVVyct3622gpuvKbPYEZEh9vrc5`, READY, source SHA matches the merge commit. Stable alias: `https://aaramora-platform.vercel.app`.
- Live HTTP 200 verified for Reading Library HTML, shared stylesheet, catalogue JSON, Reading Library runtime JS and the separate Faith and Wisdom page.
- Deployed catalogue verified at 49 records and four language groups. Live markup includes the 44px support-link target, 24px support-contact gap and opaque page-header override.
- Remaining manual gates: responsive rendered screenshots at desktop/tablet/600/390/360/320 CSS px; Day and Tonight rendered checks; keyboard, screen-reader, forced-colour and 200%/400% zoom testing; Lighthouse/performance review; independent assistive-technology, cultural/religious, native-language, clinical and safeguarding review. These are not certified by CI or HTTP checks.
- The site remains a static, privacy-first information and support-navigation prototype. No clinical approval, WCAG certification or AI runtime activation is implied.


## Consolidated calm-first release QA status · 14 December 2026

- Rechecked the current production source at `4653188cabc76682cbd708ab63569e77abff5bb1`; Vercel production deployment `dpl_8YrfigpeHbLrSWK9yncVcrkbeSCr` is READY and its source SHA matches `main`.
- Content checks run 49211465622 passed: 123 website content/safety tests, 6 reviewed-corpus retrieval tests, approved-only empty index build and 49-record catalogue validation.
- AARAMORA site checks run 49211465672 passed for 19 main/draft pages plus 404 and offline utility pages.
- Source-level homepage checks confirmed one H1, a working main skip-link target, no missing image alt attributes, non-autoplay hero video with native controls, visible 14416/112 call routes, responsive CSS, focus-visible styles, reduced-motion and forced-colour handling, increased-contrast handling, and 44px touch-target rules.
- Vercel reported no production runtime error clusters in the preceding 24 hours. This is not a complete uptime or browser monitoring report.
- Remaining gates are still open: rendered screenshots at desktop/tablet/600/390/360/320 CSS px; Day/Tonight visual comparison; real keyboard and NVDA/VoiceOver/TalkBack testing; 200%/400% zoom and forced-colour browser testing; Lighthouse/Core Web Vitals; independent WCAG 2.2 AA, cultural/religious, native-language, clinical and safeguarding review; and production CSP/network/privacy review.
- Do not claim visual, assistive-technology, performance, WCAG, clinical or safeguarding sign-off from CI/source checks. Preserve the static architecture, routes, crisis contacts and privacy boundaries.



## Reading Library cascade and grid correction · 14 December 2026

- Found why the editorial page could appear unchanged or inconsistent: `reading-library.html` loads `/site.css` after its inline page styles. Shared selectors such as `.wrap`, `.hero-grid` and `.hero h1` therefore overrode the page's locked 1200px container and 7:5 literary hero composition.
- The curated shelf markup uses `.catalog-grid`, but the page had no corresponding grid declaration. Those cards could render as a vertical list rather than the specified balanced two-column shelves.
- Corrected only page-scoped CSS in `reading-library.html`: restore 1200px editorial container, 7:5 desktop hero, literary headline scale, two-column curated shelves at desktop/tablet, one-column mobile shelves, and preserve responsive single-column hero.
- No catalogue records, shelf content/order, anchors, URLs, rights notices, source metadata, safety wording, support contacts, or JS behaviour changed. No shared CSS or catalogue data changed.
- Required verification after preview build: 49 canonical records; all original shelves and anchors; 3-column catalogue cards; 2-column curated shelves at desktop/tablet; 1-column mobile; Day/Tonight, search/filter interactions, and no horizontal overflow. Rendered screenshots and human assistive-technology checks remain manual gates.


## Reading Library reference-led editorial finish · 14 December 2026

- Applied a page-scoped editorial visual pass on `fix/reading-library-cascade-grid`, guided by the supplied literary journal, independent bookshop, catalogue-grid and restrained chip-navigation references.
- The Reading Room hero retains its original AARAMORA still-life photograph, existing headline and body copy, the 7:5 desktop structure, visible review-status note and both existing destination links. Added a compact, factual at-a-glance row for 49 source-linked entries, seven content formats and four language groups.
- Refined shelf entry links, format chips, catalogue filters, results cards, language groups, curated resource cards, book cards and licensing panel using the established warm paper, deep ink, forest and sage palette with Georgia display typography and system sans-serif controls.
- Catalogue cards are three columns on desktop, two on tablet and one on mobile. Curated shelves remain two columns on desktop/tablet and one on mobile. The design is page-scoped; `site.css`, `site.js` and `data/library.json` are not changed.
- No record, record ID, format, language group, shelf ID, source URL, rights statement, review status, support route or existing interaction was intentionally removed or rewritten. No generated book-cover art, remote font or external runtime dependency was added.
- Added a source-level regression test for the page class, hero metadata, responsive grid rules and 49/49/4 catalogue baseline.
- Source tests and deployment preview checks must pass on this exact branch. Browser-rendered review at desktop/tablet/mobile, Day/Tonight comparison, keyboard and human screen-reader checks, zoom/forced-colour review, performance audit, and independent clinical/safeguarding/language/cultural/accessibility reviews remain open until performed.


## Reading Library editorial system implementation · 14 December 2026

This is the full reference-led follow-up implementation. It supersedes the earlier small cascade-only and 2026-12-14 reference-led notes above where those notes describe the old renderer or say the catalogue JavaScript was untouched.

### Repository and scope
- Branch: `feat/reading-library-editorial-system`, created from main commit `2ef4d23667ef7f0c09580a996dfa735b16c8ac77` (PR #41 merge).
- Kept the static HTML/CSS/JavaScript architecture. Changed `reading-library.html`, `js/reading-library.js`, `service-worker.js`, and Reading Library regression tests only, plus this project memory and the QA/design documentation.
- `site.css`, `site.js`, `data/library.json`, `data/library.schema.json`, `faith-and-wisdom.html`, all original resource descriptions, external source links, IDs and shelf order are untouched.
- The original image `assets/reading-library-book-still-life.webp` remains the only hero photograph. No fake book covers, remote fonts, external scripts or runtime dependencies were introduced.

### Visual system
- Replaced the old cascade fix block with a single page-scoped editorial system. Page tokens are explicitly reasserted on `body.reading-library-page` so the later-loaded shared stylesheet cannot override the approved Reading Library paper, ink, forest, sage, parchment, border, surface or focus colours.
- The desktop Reading Room hero uses a 7:5 grid, original photograph, Georgia headline, existing introduction and pending-review note, existing two actions, original reading note and 49/7/4 factual metadata row.
- Start-here content is an editorial numbered index. Shelf navigation uses horizontally scrollable pill links. Section headers use an asymmetric 12-column composition.
- The catalogue, filters, curated shelves and book cards use a 12-column conceptual grid. Desktop catalogue cards span four columns, tablet cards span six, and mobile cards span all twelve. Curated resource/book cards span six columns on desktop/tablet and all twelve on mobile. Filter fields use 8/4-column desktop layout, two-column tablet layout and one-column mobile layout.
- Resource cards distinguish format, access, rights, title, edition, contributors, source, description, language, script, subjects, available formats, accessibility, full reuse terms, editorial review state and source verification dates. Long rights/review information remains visible; card content is not truncated to fake uniform height.

### Catalogue controller
- Catalogue records are rendered using the existing canonical JSON. The data file is not modified.
- Search now indexes native and transliterated titles, edition, contributors and roles, source name and URLs, language/script/subjects/traditions, access, formats, rights and accessibility metadata.
- All existing filters still combine, including the seven content-type chips, language aliases, tradition, access, rights, reading level and file format. Sorting, reset, counts, no-results and load-error states remain available.
- The page-wide search now queries the current DOM entries when the search is run and observes the asynchronous catalogue region so an active query also applies to records inserted after fetch.
- The seven format counts still overlap where a record has more than one content type.
- The service-worker cache is bumped from `aaramora-support-v7` to `aaramora-support-v8` so the changed first-party controller is not indefinitely masked by a stale cache.

### Preservation
- Canonical catalogue JSON remains 49 records, 49 unique IDs, four language groups and all seven content formats.
- The original shelf anchors remain: `free-downloads`, `workbooks-and-articles`, `relationship-open-learning`, `attachment-books`, `novels-and-classics`, `github-shelves` and `licensing` on the Reading Library; `scripture-shelf` and `faith-wisdom` remain on the separate Faith and Wisdom page.
- Support links remain Tele-MANAS 14416 and Emergency 112; the shared navigation, active Library state, Quick Exit, Tonight Mode, review-status language, footer, privacy boundary and rights notices remain.

### Verification performed against exact branch head `b9e5df0d5797c2ca2cf78b4073643e70c8c63374`
- `node --check site.js`: passed.
- `node --check js/reading-library.js`: passed.
- `python3 -m unittest discover -s tests -p 'check_*.py' -v`: 129 tests passed.
- `node scripts/check-site.mjs`: passed for 19 main/draft pages plus 404/offline utility pages.
- `node scripts/check-public-site.js`: passed for 21 pages.
- `python3 scripts/check_catalogue.py`: passed; 49 records, four language groups, 22 scheduled Indian languages and all seven formats with the existing per-format counts.
- Chromium against a local static server of this exact branch head rendered 49 unique catalogue cards with no page/console errors. At 1440px the hero computed to 661.5px / 472.5px inside a 1200px container; catalogue cards measured 385px across three columns; curated shelf cards measured 589px across two columns; the filter panel used a 12-column desktop grid.
- Responsive browser checks at 1440, 1280, 1024, 900, 768, 600, 390, 360 and 320 CSS px recorded no page-level horizontal overflow.
- Interaction checks: Video chip returned 8 records; combined Hindi + Hindu filters returned 2; reset restored 49 and the All button state; recently verified sort selected successfully; a no-match query displayed the empty state; library-wide search for BaniDB returned 2 visible records and clearing it restored all 49; Tonight Mode switched the body and resource-card surfaces to the dark palette and returned to Day mode; both support routes, Quick Exit and Tonight control were present.
- Forced-colour mode was emulated in Chromium. The page ran without browser console/page errors. This does not replace manual keyboard/focus inspection in an actual high-contrast operating system.

### Deployment and remaining gates
- A fresh Vercel deployment for the latest branch head was not available during this pass: the Vercel integration returned a team build-rate-limit error. The previously created preview deployment is for an earlier commit and must not be represented as the latest branch preview.
- No production deployment or merge was performed. Production remains at the prior main deployment until the pull request is reviewed and merged.
- Still required: real keyboard-only walkthrough; NVDA/VoiceOver/TalkBack; 200% and 400% browser zoom at actual browser zoom settings; a focus-visible screenshot in forced-colour mode; Lighthouse/Core Web Vitals; independent accessibility, native-language, cultural/religious, clinical and safeguarding reviews. No WCAG certification or clinical/safeguarding approval is claimed.


## Manual Vercel preview deployment recovery · 14 December 2026

- Git-triggered Vercel preview was rate-limited at the team's Hobby deployment quota (Vercel bot reported `api-deployments-free-per-day`, retry in 24 hours). The PR's four GitHub Actions checks passed.
- Recovered a safe preview using Vercel's deployment API with the existing GitHub connection and the exact PR head commit `270ce1e59742afc6795cc77986a4623f60e9871e`. The request omitted a production target and resolved as a preview.
- Deployment `dpl_FknTVLZWexU83Mk6rG15gFPGhqP9` reached READY. Unique deployment URL: `https://aaramora-platform-bftbrqbsw-httpsgithubcomefigma54-devpp.vercel.app`. Branch alias: `https://aaramora-platform-git-feat-5fbaa7-httpsgithubcomefigma54-devpp.vercel.app`.
- The branch alias returns HTTP 200 and serves the latest editorial page. Page HTML, Reading Library controller, shared CSS/JS, catalogue JSON and service worker return HTTP 200. The browser loads 49 records with 49 unique IDs, approved paper token `#F6F3EB`, correct editorial grid, and both national support contacts.
- Chromium on the hosted preview reported 49 records and 49 unique IDs; original hero image loaded; Tele-MANAS 14416, Emergency 112 and Quick Exit present; no failed network responses or browser console errors.
- GitHub combined status for the deployed commit now reports Vercel success. Vercel also posted the READY preview link in PR #42. The previous rate-limit failure comment is historical and superseded by this later successful deployment.
- This is a preview only. No production alias or production deployment was changed.


## Reading Library · seven-tradition visual entry shelf · 14 December 2026

- Added a visual tradition index to the Reading Library's Faith and Wisdom entry section, linking directly to the seven existing tradition anchors on `faith-and-wisdom.html`: Hindu, Sikh, Islamic, Christian, Buddhist, Jain and Jewish.
- The index uses only existing repository artwork and keeps its real identity visible: edition title pages, manuscript folios and contextual photographs are labelled accurately; it does not present historical folios or generic imagery as modern publisher jackets.
- Each card is a navigation preview, not a duplicate catalogue record. The detailed Faith and Wisdom page remains the canonical home for tradition-specific descriptions, edition notes, source links and rights explanations.
- Desktop uses a consistent three-column grid, tablet two columns and mobile one column. Images use `object-fit: contain` to preserve page proportions.
- Advanced the service-worker cache to v10 and precached the seven local preview images for offline availability. Catalogue JSON, all 49 IDs, original shelves and static architecture remain unchanged.
- Automated regression tests added for all seven destinations, artwork disclosures and offline image precaching. CI must pass before merge. Keyboard/screen-reader, forced-colour, zoom and independent cultural review remain manual release gates.


### Jewish tradition image provenance follow-up
- The previous Jewish preview referenced `torah-scroll-photograph.webp`, which was absent from the repository tree and could make the service-worker install fail because `cache.addAll()` rejects a missing core asset.
- Replaced that missing path with the existing `tanakh-jps-1917-title-page.webp` asset. The card now describes it as a JPS 1917 title page and explicitly leaves image provenance / edition-rights confirmation as a manual review item; no licence claim is made.
- Updated both Reading Library and Faith and Wisdom image references, the offline cache, and regression assertions. Confirm the asset's original source file and rights before production release.


### Reading Library release-gate follow-up — 14 December 2026
- The JPS 1917 title-page preview now links to its Wikimedia Commons source record. Commons identifies the 1917 scan as sourced from Internet Archive, authored by the Jewish Publication Society of America and public domain in the United States, while warning that other countries may differ. India-specific legal review and exact local asset correspondence remain open.
- `docs/review/READING_LIBRARY_RELEASE_GATES.md` is the current source of truth for remaining rights, independent cultural/religious review, keyboard, screen-reader, zoom and forced-colour gates. Automated assertions are evidence only, not human approval or WCAG certification.


### Reading Library production verification — 14 December 2026
- PR #43 merged and closed. Production `main` commit: `6ba296924d3df30c88809211ea4f8045fa6d7752`. Vercel production deployment for this exact commit reports `READY`.
- Live `/reading-library` and `/faith-and-wisdom` both returned HTTP 200. Nine tradition-related WebP image assets plus the Reading Library hero image returned HTTP 200.
- Live HTML includes all seven tradition sections, descriptive alt text, skip links and visible-focus styling. Source CSS includes desktop/tablet/mobile breakpoints, reduced-motion and forced-colour fallbacks. Reading Library filter/search/sort handlers remain present in `js/reading-library.js`.
- GitHub Actions push workflows on the merge commit passed (Content checks and AARAMORA site checks).
- Static/source and HTTP checks are complete. Do not describe real device viewport rendering, 200%/400% zoom, keyboard-only, NVDA/VoiceOver/TalkBack, India-specific image rights or independent cultural review as completed. Those remain open manual gates in `docs/review/READING_LIBRARY_RELEASE_GATES.md`.


## Reading Library: consolidated editorial grid and source-backed book art (14 December 2026)

- Replaced the multi-generation inline CSS pile in reading-library.html with one page-scoped stylesheet at assets/css/reading-library.css. The shared site stylesheet remains loaded first; shared navigation, Quick Exit, support ribbon, footer and Tonight Mode remain in the existing global architecture.
- Locked the editorial palette to warm paper #F6F3EB, deep ink #203C34, forest #20483D, soft sage #E8EEE6, parchment #F7F0E4, quiet border #D9E1D8, warm surface #FFFEFA, muted text #536157, metadata #64746A and focus #1E5E91.
- Rebuilt the literary hero on a 12-column 7:5 split, then established one 12-column layout system. Catalogue results are 3 columns on desktop (each card spans 4/12), 2 columns at 1050px and 1 column at 700px. Curated shelves remain 2 columns on desktop/tablet and 1 on mobile. The Faith & Wisdom visual index follows 3/2/1.
- Reworked catalogue cards to display a source-matched cover/folio where the exact record has an existing edition-specific asset. Long edition, language, accessibility, rights and editorial-review detail remains available inside accessible disclosure panels; rights status labels and source actions remain visible.
- Added existing source artwork to four individual open-book cards in the free/open shelf: Capacity to Connect, Psychology 2e, Doing What Matters in Times of Stress and Mental Health Continuum. No generated covers were introduced. Copyrighted attachment titles without approved exact-edition artwork remain typographic bibliography cards.
- Kept all 49 JSON catalogue records and their IDs unchanged; preserved the original nine page sections and the Faith & Wisdom tradition shelves. Search, filters, sorting, reset, language aliases and source URLs retain the vanilla-JS catalogue architecture.
- Advanced the service-worker cache to v11 and precached the new page CSS and exact local cover assets.
- Actual 200%/400% zoom, keyboard-only and NVDA/VoiceOver/TalkBack checks remain human QA gates; static assertions do not claim those tests are completed.

- Catalogue filter toolbar has three equal columns on desktop, two on tablet and one on mobile; search spans two columns on desktop and the full row on tablet/mobile.


## Reading Library · bookshop-style gallery and category discovery · 15 December 2026

- New branch `feat/reading-library-bookshop-gallery-v2` is based on production `main` commit `cb5575cec25c4d7b16b805667821196dca195101`; production has not been changed.
- Benchmarked ten public bookshop/catalogue sites and recorded their patterns in `docs/RESEARCH_SOURCES.md`. Adapted shelf-led browsing, visible global search, subject taxonomy, cover-led cards and editorial recommendation entry points; intentionally omitted commerce affordances such as prices, baskets and checkout.
- Moved the existing library-wide search into the hero; added six quick-browse shelves for wellbeing, relationships, faith, open books, classics and source collections.
- Static resource/book cards now use source-matched cover imagery where available or clearly disclosed AARAMORA original artwork/category illustrations. The dynamic 49-entry catalogue uses exact source art for matching works and a labelled category illustration fallback for directory, article, audio, video and image records. No generic art is presented as an authentic publisher jacket.
- Static grid is three columns on desktop, two on tablet and one on mobile. Dynamic catalogue and filter grid retain their 3/2/1 responsive rules. Palette remains the locked warm ivory / deep ink / forest / sage / parchment tokens.
- All 49 catalogue records, IDs, source URLs, rights/reuse notes, nine existing section anchors, filters, language aliases, sort and reset logic remain intact. Service-worker cache advanced to v12 for new local visual assets.
- Automated tests are being expanded for the six browse routes, hero search location, complete dynamic visual fallback, source/rights labels and offline precaching. Browser screenshot/keyboard/assistive-tech/zoom QA remains a manual release gate.
# AARAMORA — Project Memory

**Last updated:** 13 December 2026  
**Current state:** Static website prototype; chatbot and model integration disabled.

## Homepage: emotional safety enhancements · 13 December 2026

Added three small copy and layout additions to `index.html` without removing anything.

**What was added:**

1. **Hero trust nudge** (`.hero-trust-nudge`) — a single sentence below the two hero CTAs: "No account needed. Nothing you write here is saved or sent anywhere." Addresses privacy anxiety at the first moment of arrival. 82px font, muted green, max-width 460px so it doesn't overpower the CTAs.

2. **Support section copy** — enhanced the sub-heading from "These government services are separate from AARAMORA" to "These are government services staffed by real people. AARAMORA cannot receive alerts or dispatch help — these numbers connect you directly." Makes the human reality of 14416 and 112 clearer without changing the information.

3. **Done for today note** (`.done-today`) — added at the bottom of the pathways section, inside a `role="note"` div: "Done for today? That is completely fine. You can come back whenever it feels right — or not at all. If you need someone to talk to now, find support here." Directly implements the strategy report recommendation to celebrate visitors who leave rather than pressuring continued engagement.

**CSS added:** `.hero-trust-nudge` and `.done-today` with tonight-mode overrides. Both scoped to `.home-page`.

**Files changed:** `index.html`, `site.css`.  
**Tests:** 34 enhancement checks, 83 + 64 + 18 existing checks — all pass, 0 failures.  
**Central product principle applied:** A person should never feel they have another task to complete, that something is wrong with them, or that they must keep using the site to get better.

## Homepage: A Map of Small Steps · 13 December 2026

Replaced the three-card `.pathway-grid` on `index.html` with a distinctive asymmetric journey layout (`.steps-journey`).

**What changed:**
- `.pathway-grid` and three `.pathway` anchor elements removed from `index.html`.
- New `.steps-journey` element with three `.step-path` anchors replaces them. Each has a step number, inline SVG illustration (no external asset dependency), label, description and call-to-action text.
- Destinations unchanged: `wellbeing.html`, `tools.html`, `access-map.html`.
- All existing copy preserved; new editorial heading "There is no single right place to begin." replaces "Where would you like to begin?".
- Eyebrow updated from "Choose what feels useful" to "A map of small steps".

**Visual direction:**
- Asymmetric stepped layout: each pathway shifts 32px further right at desktop (0 / 32px / 64px), creating a journey feeling rather than a grid.
- Thin vertical contour line in the left margin connects the three steps.
- Each step has its own inline SVG illustration: layered pages (Understand), botanical bloom (Try something small), two figures with a meeting-point glow (Find a person).
- Warm sage/ivory illustration backgrounds, forest green text, ochre accent.
- Hover: subtle background tint + 2px lift on illustration block.
- Tonight mode: dark forest palette throughout.
- Mobile: asymmetry collapses to a clean vertical sequence; illustration hidden at 400px and below to preserve readability.
- `prefers-reduced-motion`: all transitions disabled.

**Files changed:** `index.html`, `site.css`.

**Tests after this change:** 83 + 64 + 18 + 17 = 182 checks, 0 failures.

**Release status:** merged into `main` through PR #27 (merge commit `9a7d8b1`). Published to production at `https://aaramora-platform.vercel.app` by Vercel deployment `dpl_99qJf9qVyrzBKPBjfFANP44HPUas` (READY). Live homepage smoke check confirms the `.steps-journey` markup and new heading; the old `.pathway-grid` is absent. The shared stylesheet, site script, Get Help page, Access Map page, and both homepage photo assets returned HTTP 200.



Merged from branch `feat/homepage-map-of-small-steps`; production is serving merge commit `9a7d8b1`.

### What was implemented

**Task 11 — Breadcrumb navigation** (all 17 non-index HTML pages)  
Added `<nav aria-label="Breadcrumb">` with `<ol>` structure immediately after the opening `<main>` tag on every non-index page. The last item carries `aria-current="page"`. Pages using the shared `page-main wrap` class inject the breadcrumb inside that element. Pages with inline-style layouts (relationships, check-ins, reading-library, yoga-and-breath, wellbeing) use a `.breadcrumb.wrap` class so the breadcrumb inherits the page's horizontal padding. The homepage (`index.html`) deliberately has no breadcrumb.

**Task 13 — Back to calm links** (5 deep pages)  
Added `<a class="back-calm">← Back to home</a>` immediately after the breadcrumb on `yoga-and-breath.html`, `womens-health.html`, `research.html`, `community.html`, and `gentle-activities.html`. The link targets `index.html` (the confirmed calm destination). The link does not replace or obscure the support ribbon, quick exit, or any crisis route.

**Task 12 — access-map.js robustness**  
- Fixed hardcoded count `"of 25 source-listed services"` → now uses `data.services.length` (derived from dataset).  
- Fixed mojibake separator: original file stored `┬╖` (double-encoded UTF-8 middot); replaced with Unicode escape `\u00b7`.  
- Added null-safety guards on all field accesses (`f.name||""`, `.filter(Boolean)`, optional `officialSourceUrl`/`mapUrl` checks).  
- All text set through `textContent` — no HTML injection path.  
- External links retain `rel="noopener noreferrer"`.  
- 14416/112 fallback message preserved in catch block.  
- No cost or language filters added — dataset contains no verified cost or language fields.

**Task 14 — Tonight mode CSS** (site.css)  
Added tonight-mode token overrides for `.breadcrumb` and `.back-calm` elements. These use the existing token variables and confirmed tonight palette (`#9DBDAE` for muted links, `#E8E2D6` for active text). `prefers-reduced-motion` respects the existing site pattern.

**Task 15 — Documentation**  
Updated `brain.md` and `docs/DESIGN_SYSTEM.md`. Created `.gitignore` to protect `.env.local`, `.vercel/`, `design-system-original.patch` and common scratch files.

**Task 10 — Language selector**  
No change made. The existing `id="support-language"` selector on `get-help.html` is the only language-switching element and is correctly scoped to the support page. The dataset does not support site-wide language switching. No fake site-wide switcher was added.

### Pages changed
`about.html`, `access-map.html`, `check-ins.html`, `community.html`, `gentle-activities.html`, `get-help.html`, `offline.html`, `privacy.html`, `reading-library.html`, `relationships.html`, `research.html`, `tools.html`, `trust.html`, `wellbeing.html`, `womens-health.html`, `yoga-and-breath.html`, `site.css`, `access-map.js`, `.gitignore` (new).

### Tests run
- `node --check site.js` → exit 0  
- `node --check access-map.js` → exit 0  
- 83 feature acceptance checks (`run-checks.js`) → 83 PASS, 0 FAIL  
- 64 HTML/JSON integrity checks (`node-validate.js`) → 64 PASS, 0 FAIL  
- Python test suite: not run — no Python runtime on this machine. Must run in GitHub Actions.

### Remaining review requirements
- Python test suite (CI/GitHub Actions): `tests/check_access_map.py`, `check_navigation_enhancements.py`, etc.
- Full WCAG 2.2 AA contrast audit: breadcrumb and back-calm colours pass token-level design intent; numeric contrast ratios require browser or dedicated tooling.
- Screen-reader and keyboard testing: not done in this session — requires human QA.
- Hindi/Marathi native-speaker review of `get-help.html` draft translations: **not complete**.
- Women's health, research clinical sign-off: **not complete** — pages remain noindex draft.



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

The latest confirmed production deployment before PR #29 is source commit `9a7d8b1` (Vercel deployment `dpl_99qJf9qVyrzBKPBjfFANP44HPUas`, READY) on the stable alias above. PR #29 is merged to main at `27062f8`; the newer calm-first changes were previewed, but no production deployment of `27062f8` is recorded.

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


## 17. Homepage photo visibility adjustment · 10 December 2026

- The relaxation and encouragement photo cards were moved from below the “A smaller first step” links to directly below the main pathways introduction, before the three primary illustrated route cards.
- Cards are compact horizontal image-and-copy layouts on desktop/tablet and become stacked image cards on narrow mobile.
- Existing primary routes, help information and all secondary sections remain. The adjustment changes presentation order only.


## Homepage redesign CI regression follow-up · 13 December 2026

- GitHub Actions run 992 on merge commit `9a7d8b1` executed 115 Python tests and reported 2 failures plus 1 error in `tests/check_homepage_redesign.py`.
- Root cause was stale test expectations for the superseded `.pathway-grid`, the previous heading, and three external illustration image paths. The merged homepage intentionally uses `.steps-journey`, the heading `There is no single right place to begin.`, and three inline SVG illustrations.
- PR #28 updates the regression tests to verify the live structure, the order of homepage photo cards, inline illustrations, and the preserved `wellbeing.html`, `tools.html`, and `access-map.html` destinations.
- GitHub Actions run 998 for PR #28 completed successfully: website content and safety checks, approved-only retrieval-index build, local lexical retrieval checks, and reading-library catalogue validation all passed.
- PR #28 was merged to main at `36312e6`; its test-only correction did not require a production redeployment.
- Visual browser review at desktop/tablet/mobile, keyboard-only checks, and manual screen-reader/zoom review remain separate open quality gates. Do not claim WCAG 2.2 AA certification.


## Calm-first visitor experience · 13 December 2026

A focused first-visit improvement was prepared on `feat/calm-first-visit-experience`.

- The homepage exposes the existing approved national human-support routes in a top support ribbon before the sticky header: Tele-MANAS 14416 and Emergency 112. The existing help section and service details remain in place.
- The primary three-pathway journey now appears immediately after its heading. Optional pause/encouragement photo cards have moved below those primary choices, reducing competition at the first decision point without removing content.
- The pathway introduction explicitly states: "Every option is optional. No account is needed."
- The optional pause heading and description use direct language and make skipping clear.
- Day/Tonight appearance choice is remembered on the visitor's device under the non-personal local-storage key `aaramora-theme`. Only `day` or `tonight` is stored. Form entries, safety-plan text, appointment notes and relationship reflections remain unpersisted and are never written to this preference.
- Privacy and Trust pages disclose the appearance preference. The shared static architecture, existing routes, crisis wording, content, images, and no-account model remain.
- Tests were updated to verify support-route placement, primary-choice order, optionality, and the narrow theme-preference storage boundary.
- This branch is for review. Do not deploy until CI and visual checks pass. Manual desktop/mobile, keyboard, screen-reader and zoom reviews remain separate and are not claimed.


## Crisis information and editorial clarity pass · 13 December 2026

Working branch: fix/crisis-copy-and-editorial-cleanup, based on main at 27062f8.

- Tele-MANAS 14416 official DGHS and Tele-MANAS service pages were checked on 13 December 2026. Public support copy states that the service is free, available 24×7 and described as available in 20 Indian languages. It is national tele-mental-health support, not a dedicated suicide-only line. Named human review remains pending.
- ERSS 112 remains source-checked 24 November 2026; its check date was not advanced without a new verification.
- The Get Help page gives a direct 14416 route for mental-health support and a direct 112 route for immediate danger. The Understand page links to Get Help.
- The proposed direct suicide/self-harm paragraph is stored only in docs/CONTENT_GOVERNANCE.md as a draft. It is not public copy. A named qualified clinician and safeguarding reviewer must approve the exact wording before publication.
- The 10 main Understand guides now use native collapsed-by-default details accordions with a source link, author and explicit pending clinical-review line.
- The nine Relationship Corner guides now use native accordions with pending clinical and safeguarding review lines. The 40 glossary terms were already native details accordions and remain intact.
- The Relationships public page no longer includes 181. Only the approved national routes, 14416 and 112, remain.
- Public implementation notes were removed or rewritten: About file paths/manifest note, Yoga internal rubric note, homepage relocation notes on Research and Women's Health, and the Reading Library future-build tools panel. General AI-ingestion and rights restrictions remain in project documentation and item-specific source notices.
- Source wording uses Source checked [date]. Empty mailto links were replaced by a visible notice because no monitored feedback email address has been provided. Do not invent a public contact address.
- The codebase remains a static multi-page HTML/CSS/JavaScript site. There is no src/partials folder or build.mjs; no new template compiler or build system was introduced.
- PR/CI, visual review at desktop/tablet/mobile, keyboard testing, screen-reader/zoom review and production deployment remain pending for this branch.


## Site accessibility and navigation continuation · 13 December 2026

- Branch: `feat/a-a-2026-shared-accessibility-and-safety`, based on the PR #30 merge commit.
- Confirmed repository architecture remains root-level static HTML/CSS/JavaScript. The proposed `src/partials/` + `build.mjs` system was not in the checked repository snapshot; this branch does not create a competing `dist/` output tree.
- Added canonical URLs and extensionless internal links for the primary public routes; updated the public sitemap and added Vercel clean-URL/security headers.
- Updated Privacy to explain the single `aaramora-theme` local-storage preference and to distinguish browser-only tool content from technical logs a hosting provider may process. DPDP wording is cautious and is not a compliance certification.
- Added Trust Ledger page review rows with author/reviewer/date placeholders, a changelog and explicit placeholders for the feedback address and public project attribution.
- Expanded the planned-topic list on Understand without publishing clinical copy for substance use, bipolar conditions/psychosis, eating concerns or ADHD.
- Updated Access Map schema with blank optional phone, OPD hours, cost and languages fields; front-end renders those fields only when a source-verified value exists. Added a “Call before you go” note.
- Added the Safety Plan “what matters to me / reasons to stay safe” field, local copy and .txt download actions, plus a confirmation before clearing.
- Added a Gentle Activities five-minute timer, optional 5-4-3-2-1 grounding prompt and an unsaved thought field.
- Updated service-worker cache key to `aaramora-support-v4`; added the clean `/get-help` and `/tools` routes to the offline core cache.
- Added `vercel.json`, `404.html`, a public-only `sitemap.xml`, `scripts/check-site.mjs`, a GitHub Actions workflow and `docs/ACCESSIBILITY_TEST_PLAN.md`.
- Human release gates remain: confirm `[FEEDBACK_EMAIL_PENDING_CONFIRMATION]` and `[FOUNDER_OR_TEAM_NAME_PENDING_CONFIRMATION]`; assign named clinical and safeguarding reviewers; review any suicide/self-harm public copy; complete manual 320px/1280px, keyboard, screen-reader, contrast and production CSP testing.
- Still pending from the longer brief: actual shared partial/build migration, splitting Relationships into independently maintained pages, extracting Faith and Wisdom to its own page, reordering Yoga sections, and confirming the full font assets/licences. Do not report these as done.


## Faith and Wisdom and Yoga order follow-up · 13 December 2026

- Added `faith-and-wisdom.html`; sacred-text shelves are now separate from Reading Library. Main Reading Library links to the new route. Its public sitemap entry and Node invariant test are included.
- Reordered Yoga and Breath with Safety first, then optional practices and draft transcripts/audio information, then collapsed evidence disclosures. Four evidence cards now use native `details` elements.
- Clinical, safeguarding, qualified yoga-professional and native-language review remain pending. No reviewer names or approvals have been invented.


## All-page crisis support and CI check continuation · 13 December 2026

- Clickable 14416 and 112 links were added to About, Trust, Privacy, Research, Community and Offline after the all-page scan found text-only routes.
- The Node site checker now includes all three noindex draft pages and separately audits `404.html` and `offline.html`.
- Latest checked head: `cda7b547cbd63a0303e73e1c626c269521cbfc22`; content/safety CI passed (122 tests), retrieval CI passed (6 tests), site invariant workflow passed.
- These CI results do not mean visual, browser, screen-reader, clinical, safeguarding or production deployment checks are complete.


## Relationships split and PR conflict resolution · 14 December 2026

- Rebased the site-completion work on the current `main` after PR #32 was merged. Kept newer main versions of shared safety, privacy, provider-data, homepage, offline and security files instead of replacing them with older branch snapshots.
- Split Relationship Corner into Safety First (`relationships.html`), Reflections (`relationship-reflections.html`) and the searchable Glossary (`relationship-glossary.html`). All 40 glossary terms and nine relationship guides remain present with pending review status.
- Added first-party relationship and Reading Library scripts, a Start Here list, and source/review links.
- Added the missing review notes, Trust Ledger entries, sitemap routes, public-site invariant checker and CI integration.
- Merged non-conflicting CSS additions into the current main stylesheet; retained current main rules where selectors already existed.
- This is a review-branch change only. Clinical, safeguarding, browser, screen-reader and human review remain pending. No production deployment is claimed.


## Homepage photo-led pathway refinement · 14 December 2026

- Replaced the three inline pathway SVGs with local photo-style WebP imagery for Understand, Try something small and Find a person. Images remain decorative (`alt=""`) because each destination already has a visible text label and explanation.
- Kept all three images first-party and added them to the service-worker app shell. Cache namespace bumped to `aaramora-support-v6`.
- Repositioned the existing Optional Pause photo subjects independently: relaxation focuses toward the right side of its source image; encouragement focuses toward the left. The original photo files are unchanged.
- The small-screen pathway layout retains the images down to 320px instead of hiding them.
- New pathway images are AI-generated photo-style illustrations, not documentary photographs and not actual AARAMORA users, clinicians or service providers. See `docs/IMAGE_CREDITS.md`.
- Updated homepage regression tests to assert the three local assets, lazy loading, decorative alt text, offline caching and lower-card focal classes.


## Reading Library editorial redesign · 14 December 2026

### Locked decisions
- Visual identity: editorial literary journal; catalogue density: balanced; hero direction: literary.
- AARAMORA palette: warm paper #F6F3EB, deep ink #203C34, forest #20483D, soft sage #E8EEE6, parchment #F7F0E4, quiet border #D9E1D8 and keyboard focus #1E5E91.
- Georgia serif for hero, section and resource titles; system sans-serif for body, metadata and controls. No remote font dependency.
- Content width 1200px; catalogue grid 3 columns desktop, 2 tablet, 1 mobile; curated shelves 2 columns desktop/tablet and 1 mobile; filters 3/2/1 columns by breakpoint.

### Preservation baseline verified on main before implementation
- `data/library.json`: 49 records with all existing record IDs unchanged; four language groups; seven content types (book, video, audiobook, audio, article, blog, image).
- Main Reading Library retains the original catalogue and six non-faith shelf/content sections; scripture and Faith & Wisdom remain on the separate `faith-and-wisdom.html` page. Existing anchor IDs and navigation destinations are preserved.
- Existing page-level source, licence, rights, accessibility, provenance, editorial-review and verification details remain in place. The JSON catalogue and `js/reading-library.js` filter/render logic are not modified by the visual pass.
- Original hero image remains `assets/reading-library-book-still-life.webp`; shared navigation, support ribbon, Quick Exit, Tonight Mode and service-worker architecture remain.

### Implementation
- Branch: `feat/reading-library-editorial-redesign`, created from the post-homepage-merge main commit.
- Replaced the conflicting/duplicated inline page CSS with one consolidated page-scoped design system and explicit responsive grid rules.
- No catalogue data, record IDs, record metadata, source URLs, rights text, original shelf IDs, support routes or runtime dependencies changed.

### QA and remaining gates
- Automated repository CI and catalogue validator must run against the branch before merge.
- Visual comparison is still required at desktop, tablet, 600/390/360/320 CSS px, plus Day and Tonight modes.
- Human keyboard, screen-reader, forced-colour, zoom, native-language, cultural/religious, clinical and safeguarding reviews remain separate gates. No WCAG certification or clinical approval is implied.
- No production deployment is included in this branch.


## Reading Library editorial redesign — merged and production verified · 14 December 2026

- PR #39 merged into `main`; merge commit: `8e589be1f238dacd1f5cd24b113791400af77550`.
- GitHub Actions: all four push/pull_request runs for the site invariant and content-check workflows passed on the PR head.
- Vercel production deployment: `dpl_HFVVyct3622gpuvKbPYEZEh9vrc5`, READY, source SHA matches the merge commit. Stable alias: `https://aaramora-platform.vercel.app`.
- Live HTTP 200 verified for Reading Library HTML, shared stylesheet, catalogue JSON, Reading Library runtime JS and the separate Faith and Wisdom page.
- Deployed catalogue verified at 49 records and four language groups. Live markup includes the 44px support-link target, 24px support-contact gap and opaque page-header override.
- Remaining manual gates: responsive rendered screenshots at desktop/tablet/600/390/360/320 CSS px; Day and Tonight rendered checks; keyboard, screen-reader, forced-colour and 200%/400% zoom testing; Lighthouse/performance review; independent assistive-technology, cultural/religious, native-language, clinical and safeguarding review. These are not certified by CI or HTTP checks.
- The site remains a static, privacy-first information and support-navigation prototype. No clinical approval, WCAG certification or AI runtime activation is implied.


## Consolidated calm-first release QA status · 14 December 2026

- Rechecked the current production source at `4653188cabc76682cbd708ab63569e77abff5bb1`; Vercel production deployment `dpl_8YrfigpeHbLrSWK9yncVcrkbeSCr` is READY and its source SHA matches `main`.
- Content checks run 49211465622 passed: 123 website content/safety tests, 6 reviewed-corpus retrieval tests, approved-only empty index build and 49-record catalogue validation.
- AARAMORA site checks run 49211465672 passed for 19 main/draft pages plus 404 and offline utility pages.
- Source-level homepage checks confirmed one H1, a working main skip-link target, no missing image alt attributes, non-autoplay hero video with native controls, visible 14416/112 call routes, responsive CSS, focus-visible styles, reduced-motion and forced-colour handling, increased-contrast handling, and 44px touch-target rules.
- Vercel reported no production runtime error clusters in the preceding 24 hours. This is not a complete uptime or browser monitoring report.
- Remaining gates are still open: rendered screenshots at desktop/tablet/600/390/360/320 CSS px; Day/Tonight visual comparison; real keyboard and NVDA/VoiceOver/TalkBack testing; 200%/400% zoom and forced-colour browser testing; Lighthouse/Core Web Vitals; independent WCAG 2.2 AA, cultural/religious, native-language, clinical and safeguarding review; and production CSP/network/privacy review.
- Do not claim visual, assistive-technology, performance, WCAG, clinical or safeguarding sign-off from CI/source checks. Preserve the static architecture, routes, crisis contacts and privacy boundaries.



## Reading Library cascade and grid correction · 14 December 2026

- Found why the editorial page could appear unchanged or inconsistent: `reading-library.html` loads `/site.css` after its inline page styles. Shared selectors such as `.wrap`, `.hero-grid` and `.hero h1` therefore overrode the page's locked 1200px container and 7:5 literary hero composition.
- The curated shelf markup uses `.catalog-grid`, but the page had no corresponding grid declaration. Those cards could render as a vertical list rather than the specified balanced two-column shelves.
- Corrected only page-scoped CSS in `reading-library.html`: restore 1200px editorial container, 7:5 desktop hero, literary headline scale, two-column curated shelves at desktop/tablet, one-column mobile shelves, and preserve responsive single-column hero.
- No catalogue records, shelf content/order, anchors, URLs, rights notices, source metadata, safety wording, support contacts, or JS behaviour changed. No shared CSS or catalogue data changed.
- Required verification after preview build: 49 canonical records; all original shelves and anchors; 3-column catalogue cards; 2-column curated shelves at desktop/tablet; 1-column mobile; Day/Tonight, search/filter interactions, and no horizontal overflow. Rendered screenshots and human assistive-technology checks remain manual gates.


## Reading Library reference-led editorial finish · 14 December 2026

- Applied a page-scoped editorial visual pass on `fix/reading-library-cascade-grid`, guided by the supplied literary journal, independent bookshop, catalogue-grid and restrained chip-navigation references.
- The Reading Room hero retains its original AARAMORA still-life photograph, existing headline and body copy, the 7:5 desktop structure, visible review-status note and both existing destination links. Added a compact, factual at-a-glance row for 49 source-linked entries, seven content formats and four language groups.
- Refined shelf entry links, format chips, catalogue filters, results cards, language groups, curated resource cards, book cards and licensing panel using the established warm paper, deep ink, forest and sage palette with Georgia display typography and system sans-serif controls.
- Catalogue cards are three columns on desktop, two on tablet and one on mobile. Curated shelves remain two columns on desktop/tablet and one on mobile. The design is page-scoped; `site.css`, `site.js` and `data/library.json` are not changed.
- No record, record ID, format, language group, shelf ID, source URL, rights statement, review status, support route or existing interaction was intentionally removed or rewritten. No generated book-cover art, remote font or external runtime dependency was added.
- Added a source-level regression test for the page class, hero metadata, responsive grid rules and 49/49/4 catalogue baseline.
- Source tests and deployment preview checks must pass on this exact branch. Browser-rendered review at desktop/tablet/mobile, Day/Tonight comparison, keyboard and human screen-reader checks, zoom/forced-colour review, performance audit, and independent clinical/safeguarding/language/cultural/accessibility reviews remain open until performed.


## Reading Library editorial system implementation · 14 December 2026

This is the full reference-led follow-up implementation. It supersedes the earlier small cascade-only and 2026-12-14 reference-led notes above where those notes describe the old renderer or say the catalogue JavaScript was untouched.

### Repository and scope
- Branch: `feat/reading-library-editorial-system`, created from main commit `2ef4d23667ef7f0c09580a996dfa735b16c8ac77` (PR #41 merge).
- Kept the static HTML/CSS/JavaScript architecture. Changed `reading-library.html`, `js/reading-library.js`, `service-worker.js`, and Reading Library regression tests only, plus this project memory and the QA/design documentation.
- `site.css`, `site.js`, `data/library.json`, `data/library.schema.json`, `faith-and-wisdom.html`, all original resource descriptions, external source links, IDs and shelf order are untouched.
- The original image `assets/reading-library-book-still-life.webp` remains the only hero photograph. No fake book covers, remote fonts, external scripts or runtime dependencies were introduced.

### Visual system
- Replaced the old cascade fix block with a single page-scoped editorial system. Page tokens are explicitly reasserted on `body.reading-library-page` so the later-loaded shared stylesheet cannot override the approved Reading Library paper, ink, forest, sage, parchment, border, surface or focus colours.
- The desktop Reading Room hero uses a 7:5 grid, original photograph, Georgia headline, existing introduction and pending-review note, existing two actions, original reading note and 49/7/4 factual metadata row.
- Start-here content is an editorial numbered index. Shelf navigation uses horizontally scrollable pill links. Section headers use an asymmetric 12-column composition.
- The catalogue, filters, curated shelves and book cards use a 12-column conceptual grid. Desktop catalogue cards span four columns, tablet cards span six, and mobile cards span all twelve. Curated resource/book cards span six columns on desktop/tablet and all twelve on mobile. Filter fields use 8/4-column desktop layout, two-column tablet layout and one-column mobile layout.
- Resource cards distinguish format, access, rights, title, edition, contributors, source, description, language, script, subjects, available formats, accessibility, full reuse terms, editorial review state and source verification dates. Long rights/review information remains visible; card content is not truncated to fake uniform height.

### Catalogue controller
- Catalogue records are rendered using the existing canonical JSON. The data file is not modified.
- Search now indexes native and transliterated titles, edition, contributors and roles, source name and URLs, language/script/subjects/traditions, access, formats, rights and accessibility metadata.
- All existing filters still combine, including the seven content-type chips, language aliases, tradition, access, rights, reading level and file format. Sorting, reset, counts, no-results and load-error states remain available.
- The page-wide search now queries the current DOM entries when the search is run and observes the asynchronous catalogue region so an active query also applies to records inserted after fetch.
- The seven format counts still overlap where a record has more than one content type.
- The service-worker cache is bumped from `aaramora-support-v7` to `aaramora-support-v8` so the changed first-party controller is not indefinitely masked by a stale cache.

### Preservation
- Canonical catalogue JSON remains 49 records, 49 unique IDs, four language groups and all seven content formats.
- The original shelf anchors remain: `free-downloads`, `workbooks-and-articles`, `relationship-open-learning`, `attachment-books`, `novels-and-classics`, `github-shelves` and `licensing` on the Reading Library; `scripture-shelf` and `faith-wisdom` remain on the separate Faith and Wisdom page.
- Support links remain Tele-MANAS 14416 and Emergency 112; the shared navigation, active Library state, Quick Exit, Tonight Mode, review-status language, footer, privacy boundary and rights notices remain.

### Verification performed against exact branch head `b9e5df0d5797c2ca2cf78b4073643e70c8c63374`
- `node --check site.js`: passed.
- `node --check js/reading-library.js`: passed.
- `python3 -m unittest discover -s tests -p 'check_*.py' -v`: 129 tests passed.
- `node scripts/check-site.mjs`: passed for 19 main/draft pages plus 404/offline utility pages.
- `node scripts/check-public-site.js`: passed for 21 pages.
- `python3 scripts/check_catalogue.py`: passed; 49 records, four language groups, 22 scheduled Indian languages and all seven formats with the existing per-format counts.
- Chromium against a local static server of this exact branch head rendered 49 unique catalogue cards with no page/console errors. At 1440px the hero computed to 661.5px / 472.5px inside a 1200px container; catalogue cards measured 385px across three columns; curated shelf cards measured 589px across two columns; the filter panel used a 12-column desktop grid.
- Responsive browser checks at 1440, 1280, 1024, 900, 768, 600, 390, 360 and 320 CSS px recorded no page-level horizontal overflow.
- Interaction checks: Video chip returned 8 records; combined Hindi + Hindu filters returned 2; reset restored 49 and the All button state; recently verified sort selected successfully; a no-match query displayed the empty state; library-wide search for BaniDB returned 2 visible records and clearing it restored all 49; Tonight Mode switched the body and resource-card surfaces to the dark palette and returned to Day mode; both support routes, Quick Exit and Tonight control were present.
- Forced-colour mode was emulated in Chromium. The page ran without browser console/page errors. This does not replace manual keyboard/focus inspection in an actual high-contrast operating system.

### Deployment and remaining gates
- A fresh Vercel deployment for the latest branch head was not available during this pass: the Vercel integration returned a team build-rate-limit error. The previously created preview deployment is for an earlier commit and must not be represented as the latest branch preview.
- No production deployment or merge was performed. Production remains at the prior main deployment until the pull request is reviewed and merged.
- Still required: real keyboard-only walkthrough; NVDA/VoiceOver/TalkBack; 200% and 400% browser zoom at actual browser zoom settings; a focus-visible screenshot in forced-colour mode; Lighthouse/Core Web Vitals; independent accessibility, native-language, cultural/religious, clinical and safeguarding reviews. No WCAG certification or clinical/safeguarding approval is claimed.


## Manual Vercel preview deployment recovery · 14 December 2026

- Git-triggered Vercel preview was rate-limited at the team's Hobby deployment quota (Vercel bot reported `api-deployments-free-per-day`, retry in 24 hours). The PR's four GitHub Actions checks passed.
- Recovered a safe preview using Vercel's deployment API with the existing GitHub connection and the exact PR head commit `270ce1e59742afc6795cc77986a4623f60e9871e`. The request omitted a production target and resolved as a preview.
- Deployment `dpl_FknTVLZWexU83Mk6rG15gFPGhqP9` reached READY. Unique deployment URL: `https://aaramora-platform-bftbrqbsw-httpsgithubcomefigma54-devpp.vercel.app`. Branch alias: `https://aaramora-platform-git-feat-5fbaa7-httpsgithubcomefigma54-devpp.vercel.app`.
- The branch alias returns HTTP 200 and serves the latest editorial page. Page HTML, Reading Library controller, shared CSS/JS, catalogue JSON and service worker return HTTP 200. The browser loads 49 records with 49 unique IDs, approved paper token `#F6F3EB`, correct editorial grid, and both national support contacts.
- Chromium on the hosted preview reported 49 records and 49 unique IDs; original hero image loaded; Tele-MANAS 14416, Emergency 112 and Quick Exit present; no failed network responses or browser console errors.
- GitHub combined status for the deployed commit now reports Vercel success. Vercel also posted the READY preview link in PR #42. The previous rate-limit failure comment is historical and superseded by this later successful deployment.
- This is a preview only. No production alias or production deployment was changed.


## Reading Library · seven-tradition visual entry shelf · 14 December 2026

- Added a visual tradition index to the Reading Library's Faith and Wisdom entry section, linking directly to the seven existing tradition anchors on `faith-and-wisdom.html`: Hindu, Sikh, Islamic, Christian, Buddhist, Jain and Jewish.
- The index uses only existing repository artwork and keeps its real identity visible: edition title pages, manuscript folios and contextual photographs are labelled accurately; it does not present historical folios or generic imagery as modern publisher jackets.
- Each card is a navigation preview, not a duplicate catalogue record. The detailed Faith and Wisdom page remains the canonical home for tradition-specific descriptions, edition notes, source links and rights explanations.
- Desktop uses a consistent three-column grid, tablet two columns and mobile one column. Images use `object-fit: contain` to preserve page proportions.
- Advanced the service-worker cache to v10 and precached the seven local preview images for offline availability. Catalogue JSON, all 49 IDs, original shelves and static architecture remain unchanged.
- Automated regression tests added for all seven destinations, artwork disclosures and offline image precaching. CI must pass before merge. Keyboard/screen-reader, forced-colour, zoom and independent cultural review remain manual release gates.


### Jewish tradition image provenance follow-up
- The previous Jewish preview referenced `torah-scroll-photograph.webp`, which was absent from the repository tree and could make the service-worker install fail because `cache.addAll()` rejects a missing core asset.
- Replaced that missing path with the existing `tanakh-jps-1917-title-page.webp` asset. The card now describes it as a JPS 1917 title page and explicitly leaves image provenance / edition-rights confirmation as a manual review item; no licence claim is made.
- Updated both Reading Library and Faith and Wisdom image references, the offline cache, and regression assertions. Confirm the asset's original source file and rights before production release.


### Reading Library release-gate follow-up — 14 December 2026
- The JPS 1917 title-page preview now links to its Wikimedia Commons source record. Commons identifies the 1917 scan as sourced from Internet Archive, authored by the Jewish Publication Society of America and public domain in the United States, while warning that other countries may differ. India-specific legal review and exact local asset correspondence remain open.
- `docs/review/READING_LIBRARY_RELEASE_GATES.md` is the current source of truth for remaining rights, independent cultural/religious review, keyboard, screen-reader, zoom and forced-colour gates. Automated assertions are evidence only, not human approval or WCAG certification.


### Reading Library production verification — 14 December 2026
- PR #43 merged and closed. Production `main` commit: `6ba296924d3df30c88809211ea4f8045fa6d7752`. Vercel production deployment for this exact commit reports `READY`.
- Live `/reading-library` and `/faith-and-wisdom` both returned HTTP 200. Nine tradition-related WebP image assets plus the Reading Library hero image returned HTTP 200.
- Live HTML includes all seven tradition sections, descriptive alt text, skip links and visible-focus styling. Source CSS includes desktop/tablet/mobile breakpoints, reduced-motion and forced-colour fallbacks. Reading Library filter/search/sort handlers remain present in `js/reading-library.js`.
- GitHub Actions push workflows on the merge commit passed (Content checks and AARAMORA site checks).
- Static/source and HTTP checks are complete. Do not describe real device viewport rendering, 200%/400% zoom, keyboard-only, NVDA/VoiceOver/TalkBack, India-specific image rights or independent cultural review as completed. Those remain open manual gates in `docs/review/READING_LIBRARY_RELEASE_GATES.md`.


## Reading Library: consolidated editorial grid and source-backed book art (14 December 2026)

- Replaced the multi-generation inline CSS pile in reading-library.html with one page-scoped stylesheet at assets/css/reading-library.css. The shared site stylesheet remains loaded first; shared navigation, Quick Exit, support ribbon, footer and Tonight Mode remain in the existing global architecture.
- Locked the editorial palette to warm paper #F6F3EB, deep ink #203C34, forest #20483D, soft sage #E8EEE6, parchment #F7F0E4, quiet border #D9E1D8, warm surface #FFFEFA, muted text #536157, metadata #64746A and focus #1E5E91.
- Rebuilt the literary hero on a 12-column 7:5 split, then established one 12-column layout system. Catalogue results are 3 columns on desktop (each card spans 4/12), 2 columns at 1050px and 1 column at 700px. Curated shelves remain 2 columns on desktop/tablet and 1 on mobile. The Faith & Wisdom visual index follows 3/2/1.
- Reworked catalogue cards to display a source-matched cover/folio where the exact record has an existing edition-specific asset. Long edition, language, accessibility, rights and editorial-review detail remains available inside accessible disclosure panels; rights status labels and source actions remain visible.
- Added existing source artwork to four individual open-book cards in the free/open shelf: Capacity to Connect, Psychology 2e, Doing What Matters in Times of Stress and Mental Health Continuum. No generated covers were introduced. Copyrighted attachment titles without approved exact-edition artwork remain typographic bibliography cards.
- Kept all 49 JSON catalogue records and their IDs unchanged; preserved the original nine page sections and the Faith & Wisdom tradition shelves. Search, filters, sorting, reset, language aliases and source URLs retain the vanilla-JS catalogue architecture.
- Advanced the service-worker cache to v11 and precached the new page CSS and exact local cover assets.
- Actual 200%/400% zoom, keyboard-only and NVDA/VoiceOver/TalkBack checks remain human QA gates; static assertions do not claim those tests are completed.

- Catalogue filter toolbar has three equal columns on desktop, two on tablet and one on mobile; search spans two columns on desktop and the full row on tablet/mobile.


## Reading Library · bookshop-style gallery and category discovery · 15 December 2026

- New branch `feat/reading-library-bookshop-gallery-v2` is based on production `main` commit `cb5575cec25c4d7b16b805667821196dca195101`; production has not been changed.
- Benchmarked ten public bookshop/catalogue sites and recorded their patterns in `docs/RESEARCH_SOURCES.md`. Adapted shelf-led browsing, visible global search, subject taxonomy, cover-led cards and editorial recommendation entry points; intentionally omitted commerce affordances such as prices, baskets and checkout.
- Moved the existing library-wide search into the hero; added six quick-browse shelves for wellbeing, relationships, faith, open books, classics and source collections.
- Static resource/book cards now use source-matched cover imagery where available or clearly disclosed AARAMORA original artwork/category illustrations. The dynamic 49-entry catalogue uses exact source art for matching works and a labelled category illustration fallback for directory, article, audio, video and image records. No generic art is presented as an authentic publisher jacket.
- Static grid is three columns on desktop, two on tablet and one on mobile. Dynamic catalogue and filter grid retain their 3/2/1 responsive rules. Palette remains the locked warm ivory / deep ink / forest / sage / parchment tokens.
- All 49 catalogue records, IDs, source URLs, rights/reuse notes, nine existing section anchors, filters, language aliases, sort and reset logic remain intact. Service-worker cache advanced to v12 for new local visual assets.
- Automated tests are being expanded for the six browse routes, hero search location, complete dynamic visual fallback, source/rights labels and offline precaching. Browser screenshot/keyboard/assistive-tech/zoom QA remains a manual release gate.


## Reading Library research, taxonomy and agent tooling · 15 December 2026

- New work branch: `feat/reading-library-book-research-and-agent-skills`, based on main at `b404abc8daccf5a07625d229020035996ef77f22`. Production remains unchanged.
- Expanded the bookstore/library/publisher review to 17 reference experiences with source links and India-specific sites; durable matrix is `docs/BOOK_WEBSITE_BENCHMARK.md`.
- Added a proposed tradition-aware taxonomy to `docs/BOOK_CATALOGUE_TAXONOMY.md` and machine-readable `data/reading-library-taxonomy.json`. It is deliberately not mapped wholesale onto the 49 existing records.
- Added exact-edition image sourcing and API policy in `docs/COVER_IMAGE_SOURCE_STRATEGY.md`; prohibits bulk cover crawls and keeps publisher cover, title page, manuscript folio, original art and category illustration distinct.
- Installed project-local skills under `.agents/skills/`: Anthropic frontend-design (Apache-2.0), UI UX Pro Max (MIT, intentionally partial dataset, see LOCAL-INSTALL.md), Vercel Web Interface Guidelines (MIT reference plus AARAMORA wrapper), and three AARAMORA-authored research/cover/QA skills.
- Added `AGENTS.md` and four Codex read-only subagent definitions under `.codex/agents/`; corresponding GitHub Copilot agent profiles live under `.github/agents/`.
- No global Codex config, credentials or MCP secrets were added. Native Codex agent and skill formats follow current Codex documentation.


- A second UI/UX Pro Max dataset audit confirmed Editorial Grid / Magazine and Minimalism & Swiss Style as the most relevant patterns for a publishing/library catalogue; it also surfaced the need for 4.5:1 normal-text contrast, lazy-loaded below-fold images, focus visibility with sticky headers, narrow-screen text reflow and wrapping filter chips.
- Contrast calculation found the old metadata text #64746A below 4.5:1 on light paper/sage surfaces. Changed only the small metadata token to the existing muted colour #536157 and added an automated contrast regression test. Main chosen colour swatches remain untouched.
- Clarified scope: benchmark includes 16 distinct organizations and 18 linked reference pages; this is a targeted sample, not full-domain scraping.


## Sitewide editorial design system · 16 December 2026

- Work branch: `feat/sitewide-visual-design-and-design-md`, based on current production `main` at `1c1f7f89c586729651d1cca3afa07db493034e10`. Production remains unchanged until the review PR is merged.
- Added root `design.md` as the design-agent source of truth, separating visual rules from repository implementation/safety instructions in `AGENTS.md`.
- The visual language retains Sandhya Editorial (warm paper, forest, sage, turmeric, serif headlines, system sans body) as the base and Signal Editorial (navy/emerald/cyan) as a selective feature-panel treatment.
- Added reusable responsive `.site-visual` text-plus-image panels in `site.css`, with Tonight-mode and reduced-motion support.
- Added contextual first-party local SVG art: support path, Pune directory, future community concept, gentle pause, privacy, research, tools, trust and women's wellbeing. Image meaning and non-claims are recorded in `docs/IMAGE_CREDITS.md`.
- Added an explicit AARAMORA still-life image visual to `about.html`; Home, Reading Library, Faith and Wisdom and Relationship Corner preserve their own image systems.
- Added visual coverage and local-asset integrity checks to `scripts/check-public-site.js`, plus Python regression coverage. Every public route must include a relevant image, illustration or first-party film poster.
- Service worker bumped to `aaramora-support-v19` and now precaches the added SVGs.
- Created editable Figma file `AARAMORA — Visual Design System`; foundation tokens and the sitewide visual specimen are being aligned to the repository tokens. The website code remains the production source of truth.
- References: VoltAgent Awesome DESIGN.md (format/method only), NHS Every Mind Matters accessibility statement, Headspace identity/design analyses (layout/illustration observations only). Pinterest/Awwwards are moodboard discovery references only; their visual assets are not copied.
- Validation still required on the branch: `scripts/check-public-site.js`, the homepage/regression Python suite, site checks, responsive preview and manual visual review. No production merge or deployment has been made for this design branch.


- Editable Figma foundations: [AARAMORA — Visual Design System](https://www.figma.com/design/3J9MXZSUUZ5cRYAvanGaJE/AARAMORA-Visual-Design-System?node-id=5-75), page `00 Foundations`. Created 22 colour variables, 10 layout variables, four text styles, palette/type specimens, a Signal feature-panel example and page rules. Figma Cormorant serif is a visual specimen; the production code retains Georgia/system serif.
- Canva connection was checked; no AARAMORA Brand Kit or saved AARAMORA designs were found, so no template/brand assets were imported. No Pinterest connector was available; Pinterest is a discovery reference only. No third-party image was copied into the site.


## Sitewide visual design release gate completed · 16 December 2026

- All 21 route visuals were audited against the branch tree: every route includes a contextual visual or first-party video poster. No missing local image paths, missing alt attributes or missing intrinsic dimensions were found.
- GitHub Actions latest verified commit before this log update: `f85317e27ed638bcf9b1c060e074ff462ec8188`.
- `AARAMORA site checks`: passed; `AARAMORA public-site checks passed for 21 pages`.
- `Content checks`: passed, including 168 Python tests, public-site structure/copy checks, JavaScript syntax, approved-only corpus build, lexical retrieval checks and Reading Library catalogue metadata.
- The initial validation surfaced stale service-worker cache-version assertions and a missing Access Map statement that the directory is not a ranking or endorsement. Updated those tests to v19 and added the statement to the page; the subsequent full run passed.
- Pull request [#57 — Complete AARAMORA sitewide visual design system and imagery](https://github.com/ASHISHDAITH/aaramora-platform/pull/57) is open, review-ready and mergeable. Production `main` remains unchanged; do not merge without review/approval.


## Cloudflare production host and canonical migration · 16 December 2026

- The user confirmed the public Cloudflare Worker URL opens successfully: `https://aaramora-platform.noa660219.workers.dev/`.
- Cloudflare dashboard Domains tab shows Production Worker URL enabled: `aaramora-platform.noa660219.workers.dev`; preview URL enabled as well.
- Initial Workers Static Assets deployment reports Build `#3371d0b9` successful, with initialize/clone/install/build/deploy stages all green. Worker: `aaramora-platform`; public access is enabled.
- Cloudflare is now the current public host for the static site. Vercel is retained as a fallback; no paid Vercel plan or DNS migration is required for the workers.dev address.
- Metadata migration branch: `fix/cloudflare-production-canonical-host`. The branch replaces the prior Vercel hostname in 20 live HTML routes (canonical, Open Graph and Twitter URLs), `robots.txt`, the 16-entry `sitemap.xml`, and the canonical-host regression assertion in `scripts/check-site.mjs`.
- README, deployment notes, Kiro handoff, reviewer outreach draft and Cloudflare hosting guide are updated to identify the Worker as current production.
- This metadata branch has not yet been merged or deployed. After merge, trigger a follow-up Worker build and verify the served canonical tags, sitemap, robots, all public routes, service worker, media and response headers.


## Phase 1 · Reading Library contrast and narrow-screen overflow · 16 December 2026

- Work branch: `fix/phase-1-library-contrast-mobile-overflow`, based on production `main`; no direct main-branch commits and no deployment.
- Reading Library hero foregrounds were corrected to use on-dark colors against the shared Signal navy hero: warm ivory primary text `#F6F0E1`, muted parchment `#D7D0BE`, and a light clay H1 emphasis `#F0B39A`. Kicker, lead, metadata and hero-photo caption are explicitly covered.
- The Reading Library review-status panel uses a high-contrast parchment surface and dark ink in both Day and Tonight modes.
- About page now has a page-specific body class and wrapping rules for the long pending-attribution placeholder, preventing a single unbroken token from widening the viewport.
- Trust's review register already used a labelled, focusable `.table-scroll`; that structure was retained and the shared wrapper now has explicit block sizing, `min-width:0` and contained horizontal overscroll so its wide table does not widen the page.
- No routes, anchors, 49 catalogue IDs, catalogue records, source links, crisis wording, privacy behaviour or clinical copy were changed.
- Validation status at branch creation: source changes committed; automated CI and browser viewport checks must be read from this branch's workflow results before describing them as passed. No browser screenshots, real-device, screen-reader or 200% zoom results are claimed here.


## Cloudflare Preview build fix · 16 December 2026

- PR #62 initially had passing GitHub site and content/safety checks, but the Cloudflare Workers Builds check failed on the non-production branch.
- The repository's assets-only `wrangler.jsonc` did not include a top-level `previews` block. Current Cloudflare Worker Previews require this block for `npx wrangler preview`, even when empty.
- Added `"previews": {}` on the Phase 1 branch. This adds no preview secrets or bindings and does not change the production static-assets configuration.
- Updated `docs/CLOUDFLARE_WORKERS_STATIC_HOSTING.md` to document the preview-specific requirement.
- This is a targeted fix based on Cloudflare's documented configuration requirement. Confirmed resolution depends on the next Workers Builds check; do not mark the Cloudflare build fixed until it succeeds.


## Phases 2–4 implementation · 16 December 2026

- Work branch: feat/complete-phases-2-4-release, based on Phase 1 merge 7677053d5b097692062411217dce999321820d4a. This change set was merged in PR #64 as `280e6f7735821f9987f0affd11451c46f244a330`; the merge triggered the production Workers build.
- Normalised the shared support ribbon and header across all 21 root public HTML routes, including 404 and offline utility pages. The shared shell now keeps Skip link, Tele-MANAS 14416, Emergency 112, six primary navigation destinations, current-page state, header-based Tonight Mode, Quick Exit and footer consistently available.
- Support dates are rendered from the current values in data/service-links.json: Tele-MANAS 13 December 2026 and ERSS 112 24 November 2026. No date was advanced without opening the official source.
- Moved newly added reusable page-index, guide-search, theme-control and disclosure styles into assets/css/sitewide-release.css; all public pages load it after shared and page-specific styles. The base site.css no longer owns this release-only component block.
- Added on-page indexes to Wellbeing, Check-ins, Relationships and Reading Library. The Relationships index follows the safety-first section. Wellbeing's ten existing native guide accordions now have local search, everyday-experience shortcuts and expand/collapse controls. Reading Library's existing 49-record catalogue renders an initial set of 12 matching cards with a keyboard-accessible Show more control; filters, reset, sort, exact IDs and source links remain unchanged.
- Existing deep sections in Relationships remain native disclosures; no concept, safety question or research record was removed. Check-ins' existing tools remain intact and are reachable from its index.
- Removed two exact duplicate brand-film files only after confirming matching Git blob hashes and file sizes. Canonical source exports remain assets/brand-film/aaramora-master-16x9.mp4 and assets/brand-film/aaramora-instagram-9x16.mp4; manifest now records canonical paths, hashes and sizes.
- Bumped service-worker cache to aaramora-support-v26, precached the new shared stylesheet and core long-form routes, and retained support/offline assets. Post-merge browser QA found four duplicate route URLs that made `Cache.addAll()` reject installation; PR #65 removes them and reports registration errors.
- Added regression coverage for shared-shell consistency, source-register dates, page-index anchors, Wellbeing search, 49-entry catalogue preservation, progressive pagination, media manifest and cache paths. Updated the multilingual catalogue test import to work when run directly.
- No backend, accounts, analytics, AI calls, remote font dependencies, personal-text persistence, crisis copy, health claims or rights status were changed.
- Exact-commit CI and the production Workers build passed on main. Post-merge live QA checked 21 routes at 320/360/768/1280 CSS px and found Trust page overflow at 320/360px from the unbroken pending team-name placeholder; follow-up adds a wrapping fix and regression.
- With scripts blocked, Get Help, Check-ins and Offline kept their support links and content, and Check-ins exposed its no-JavaScript helper note. The deployed v25 worker failed installation due to duplicate precache entries; PR #65 corrects the list.
- Follow-up PR #65 (`fix/trust-mobile-overflow`, commit `a786a084b39c7787617f34017c9ea34887c25e90`) passes local Node/site checks and all 187 Python tests, including the direct-run multilingual catalogue check (19 tests). GitHub site/content checks and the Cloudflare preview build passed. Preview verification at 360px/1280px found no horizontal overflow; v26 activated with 95 cached resources and served `/check-ins` offline with both support numbers. PR #65 remains open and unmerged.
- Actual zoom, complete keyboard/screen-reader/real-device QA, and clinical, safeguarding, cultural, native-language, privacy/legal and rights reviews remain open. No human approval or formal accessibility certification is implied.


## Reading Library artwork repair · 17 December 2026

- Audited the 37 local SVG assets after browser verification found three Reading Library covers failing to decode. Their author credits contained invalid uppercase XML entities; those are now correctly escaped.
- Repaired 14 first-party cover SVGs: all unresolved `stroke="undefined"` border and rule values now use the existing `#C6D3C5` cover palette. The Seven Principles title and author were repositioned to eliminate overlap.
- Added an XML/attribute regression over every SVG under `assets/`; all 37 parse and contain no unresolved `undefined` values. Bumped the offline cache from v26 to v27 for updated precached artwork.
- Local verification: 189 Python tests passed; Node and public-site checks passed; all three repaired covers decoded in Chromium at 600 × 900; Reading Library layout had no document overflow at eight tested viewport widths; Get Help and Understand illustrations loaded with alt text.
- No merge or production deployment was performed. Manual device, zoom, assistive-technology, rights and human review gates remain open.


## Understand and page-art refinement · 17 December 2026

- Refined original illustrations on Get Help, Tools, Trust and Understand; added a local 10-symbol decorative sprite to distinguish the existing Understand guides.
- Added the sprite to service-worker cache v28 and regression tests for all guide positions and precache presence. No external artwork was reused.
- Verified all 22 routes at mobile and desktop widths; the four refined pages also passed 320–1440px responsive checks. All page art loaded, the guide symbols stayed distinct in Tonight mode, and expanded guides did not overlap at mobile widths.
- Validation: 190 Python tests, 95 invariant checks, 22 main-tag checks and the 21-page public-site check passed. No merge or production deployment was performed; human, real-device and assistive-technology reviews remain open.


## Homepage pathway illustrations · 17 December 2026

- Replaced the three existing homepage pathway photos with newly authored local SVG illustrations for Understand, Try something small and Find a person.
- Kept the images decorative within existing accessible pathway links and preserved the optional pause photography.
- Bumped service-worker cache to v29 and added regression checks for new assets, precaching and stale path removal.
- Verified the three new illustrations in Chromium at 320, 375, 768, 1280 and 1440 CSS px with no horizontal overflow; all 190 Python tests and Node/site checks pass. Homepage-specific PR and release are pending.


## Homepage final photography and release polish · 17 December 2026

- PR #71 merged the three pathway cards to free Pexels photographs; PR #72 merged the first responsive card-grid polish; PR #73 merged the research-led hierarchy/accessibility refinements. These are in current main, not pending.
- The final polish branch `feat/homepage-final-photography-polish` adds two additional real photographs to the Relationship Corner and Reading Library discovery cards: Ron Lach (Pexels 8834622) and Book Hut (Pexels 35540608). Both images remain remote Pexels CDN assets; they are not local WebP files.
- Removed the unconfigured feedback-contact placeholder from the homepage footer and brought “Find a starting point” into the footer navigation. Updated the homepage-specific footer date.
- Service-worker cache advances from v30 to v31. Updated matching cache-version regression assertions in tests/check_health_topics.py, tests/check_phases_2_4.py, tests/check_reading_library.py and tests/check_homepage_redesign.py.
- CSP already allows images.pexels.com. New cards use descriptive alt text, lazy loading and intrinsic dimensions; Tonight Mode and reduced-motion styles are included.
- Release is not complete until PR checks pass, Cloudflare Workers Build succeeds and live routes/images are verified. Do not claim deployment until the new Worker version is confirmed.


## Homepage visual refinement · 17 December 2026

- Reviewed the user-provided 28.6-second screen recording of the homepage at desktop width. Preserved the established ivory/sage/forest system, clear primary hero actions, direct help strip, three primary pathways, optional-pause section, secondary discovery cards, trust panel and concise footer.
- Fixed inconsistent pathway photo heights: .step-art is now a fixed-ratio image window and its image is absolutely positioned with object-fit: cover. Desktop ratio is 16:10; narrow-screen ratio is 16:9. This prevents the first pathway's source aspect ratio from collapsing the frame height.
- Made the sticky homepage navigation background nearly opaque, with a restrained blur and shadow; added a dedicated Tonight Mode surface so page content no longer bleeds through nav labels.
- Replaced Relationship Corner discovery imagery with Pexels photo 4049510 (KATRIN BOLOVTSOVA, two adults talking on a sofa) and Reading Library imagery with Pexels photo 36051516 (Laxman Khadka, sunlit reading nook). Both remain remote Pexels CDN images. Source attribution, alt descriptions and no-endorsement guidance are in docs/IMAGE_CREDITS.md.
- Added a preconnect for images.pexels.com. Kept the images lazy-loaded and retained the existing external-host CSP allowance.
- Refined discovery-card framing, the trust strip, section spacing and footer rhythm; maintained responsive breakpoints and reduced-motion behaviour.
- Service-worker cache advanced v31 → v32. Updated cache assertions in tests/check_homepage_redesign.py, tests/check_health_topics.py, tests/check_phases_2_4.py and tests/check_reading_library.py; added checks for new photo IDs, descriptive alt text, credits, preconnect and fixed image-frame styling.
- Branch: feat/homepage-visual-finish-v32. Not deployed until PR checks, merge and a fresh Cloudflare Worker version are confirmed.


## Sitewide photography and editorial grid release · 17 December 2026

- Created branch `feat/final-sitewide-photo-grid-polish-v33` for a final sitewide visual pass.
- Replaced nine page-level abstract hero visuals with Pexels photographs: Check-ins (writing), Relationship Reflections (journaling), Relationship Glossary (conversation), Yoga & Breath (meditation), Gentle Activities (plant care), Pune Access Map (Pune street scene), Women's Health draft (portrait), Research draft (books and notes), and Community future concept (group conversation).
- Retained SVGs for brand marks, functional symbols, conceptual diagrams where a photo could mislead, privacy/offline/404 utility visuals, and the Reading Library's original vector cover art.
- Added photographer links beside each page visual and updated docs/IMAGE_CREDITS.md with source, licensing, attribution and no-endorsement guardrails.
- Optimized existing Pexels images on homepage, Get Help, Understand, Tools, Trust and Relationship Corner using responsive srcset width candidates (640/960/1440), sizes and Pexels preconnect hints.
- Added a shared responsive card-grid rhythm to assets/css/sitewide-release.css while preserving the bespoke reading-cover and Relationship Corner visual systems. Cards use consistent gutters, equal-height rows, 16:9 photo crops, quieter borders/shadows, Tonight Mode values and reduced-motion behavior.
- Advanced service-worker cache v32 → v33 and updated matching regression checks. Sitemap lastmod values advanced to 17 December 2026.
- Automated tests, live browser review and Cloudflare deployment must be verified before calling this release shipped. Pexels images remain remote CDN resources, not local WebP files. No clinical, safeguarding or accessibility sign-off is implied by visual implementation.


## Final sitewide visual polish · release v33 · 17 December 2026

- Branch: `feat/final-sitewide-photo-grid-polish-v33`.
- Extended the real-photo approach from the homepage to Check-ins, Relationship Reflections, Relationship Glossary, Yoga & Breath, Gentle Activities, Pune Access Map, Privacy, Women's Health draft, Research draft and Community future concept.
- Kept Get Help, Understand, Tools, Trust, Relationship Corner and homepage Pexels imagery, while converting existing Pexels photo tags to responsive srcset widths (640/960/1440) and adding CDN preconnect hints. New page hero photos have descriptive alt text, intrinsic dimensions, eager loading only for the primary visual, and a visible photographer/source credit.
- Added nine newly sourced photos plus the privacy notebook scene, with Pexels source pages and creator names recorded in docs/IMAGE_CREDITS.md. Stock images do not represent AARAMORA users, staff, clinicians, partner sites, real provider locations, outcomes or endorsement. The Access Map image is only a city scene and is explicitly not a route map or availability claim.
- Kept SVG marks, useful abstract diagrams, offline/404/safe-corner symbols and actual Reading Library resource-cover art rather than replacing useful first-party artwork with generic stock photos.
- Added shared responsive card-grid rules to assets/css/sitewide-release.css. Reading Library and Relationship Corner bespoke grid rules remain untouched. Added Day/Tonight colors, reduced-motion rules and page-side photo credit styling.
- Updated README visual direction, docs/DESIGN_SYSTEM.md, docs/IMAGE_CREDITS.md and this brain.md release record. Updated sitemap lastmod to 17 December 2026.
- Advanced service worker v32 → v33 and updated corresponding tests; added test coverage for the new page IDs, photographer credits, srcset candidates, preconnect hints, shared grid rules and cache version.
- Pexels resources remain remote CDN images, not local WebP files. Trust/Privacy disclosure remains accurate. No new tracking, analytics, external scripts or user-data collection added.
- Release remains pending until PR # checks pass, merge is verified, user deploys from the isolated release checkout and live routes/images/cache v33 are smoke-tested. Browser visual review across desktop/mobile/Day/Tonight, real device, keyboard, zoom and screen-reader review remain separate gates.


## Peaceful sage palette update · 17 December 2026

- User requested only a calmer navbar and overall site colour palette; no layout/content/image changes are intended.
- Created branch `feat/peaceful-sage-color-palette`.
- Shared palette is appended to `assets/css/sitewide-release.css`: paper mist #F4F7F2, soft white #FCFDF9, deep pine #263C34, sage-grey #5D7166, eucalyptus #426754, sage #E6EEE7, mist border #D9E3DB, brushed gold #B99A58, focus teal #1E6470.
- Navbar surface becomes pale opaque sage-white, nav links are muted pine-green, active/hover state is soft sage, support ribbon and footer are softened, cards/forms use warmer white surfaces, and primary buttons use eucalyptus.
- Tonight Mode is refreshed to a low-glare eucalyptus-charcoal palette while preserving readable controls and focus.
- Relationship Corner tokens and Reading Library tokens are explicitly aligned; the Reading Library keeps its deeper literary hero. Emergency warnings remain warm rose and draft/review notes remain pale amber for semantic distinction.
- Updated browser theme-color metadata, manifest colours and favicon. Added regression test in tests/check_homepage_redesign.py.
- Advanced service-worker cache v33 → v34 and updated matching cache-version assertions. Deployment must wait for both GitHub workflows and then use the isolated Cloudflare release checkout.


## Search, answer-engine and generative-engine discoverability · 17 December 2026

- Created feature branch `feat/answer-engine-discovery-seo` from the merged Peaceful Sage release.
- Revised the homepage title and social descriptions to state the India-focused mental-wellbeing and human-support purpose; added truthful Schema.org `WebSite` and `WebPage` JSON-LD only. No company registration, founder, clinician, address, reviews or ratings are asserted.
- Added page-specific Twitter title, description and image metadata across all 16 public indexable pages; corrected the previously incomplete Gentle Activities social card.
- Added root `llms.txt` with a canonical public-page map and explicit service/safety boundaries. It excludes the three noindex draft/future routes and makes no promise of indexing or AI citations.
- Added source-level and scheduled production audits for 19 public/draft routes, unique title/description/H1 metadata, social parity, canonical URLs, sitemap/robots agreement, JSON-LD and llms.txt links.
- Updated Cloudflare static build requirements so deployment fails if `llms.txt` is missing from `dist/`.
- Added project-local read-only Codex skill `aaramora-seo-aeo-geo`, Codex subagent `aaramora_discoverability_auditor` and GitHub Copilot profile. Updated AGENTS.md, the agent inventory and setup regression tests.
- Branch checks and PR review are pending; no merge or production deployment has been performed. Google Search Console and Bing Webmaster Tools remain unconnected, so no ranking/indexing/AI-citation improvement is claimed.

## Homepage trust-strip contrast repair · 17 December 2026

- Screenshot review identified a cascade conflict in the homepage trust strip: shared sitewide trust-summary rules replaced the intended pale sage surface with deep green, while older homepage heading and chip colours remained dark. The Trust Ledger CTA inherited a light foreground on a light surface, making its label appear blank.
- Added final, page-scoped day and Tonight Mode rules in `assets/css/sitewide-release.css` for the section surface, heading, supporting copy, trust-point chips and CTA. Day mode uses the peaceful sage surface with deep-pine text; Tonight Mode retains a low-glare dark surface with light text. The CTA has explicit foreground and background colours in both modes.
- Added a homepage regression test for explicit trust-strip foreground/background rules in both themes.
- No homepage copy, route, metadata, or service-worker cache content changed. Build and visual verification remain required before production deployment.

## Sitewide Quiet Garden visual polish · 17 December 2026

- Reviewed the 20.1-second desktop recording covering the homepage, sticky navigation, support section, pathways, secondary discovery cards, trust strip and footer.
- Reviewed the existing design system, homepage research brief, shared CSS and current day/night overrides before changing the palette.
- Established a role-based Quiet Garden palette: warm paper `#F7F5EF`, soft white `#FFFEFA`, deep pine `#26372F`, muted eucalyptus `#52665A`, primary green `#365C49`, sage `#E9F0E8`, and border `#DCE4DA`. Tonight Mode uses warm forest surfaces rather than pure black.
- Applied final shared CSS overrides in `assets/css/sitewide-release.css` for all public pages: support ribbon, sticky navbar, active navigation, buttons, card surfaces, section bands, form controls, footer and Tonight Mode. Retained page-specific semantic accents and urgent warning colours.
- Refined the homepage hero, support band, pathway cards, discovery panels and trust strip. Removed the older multi-colour navbar stripe from the final visual cascade.
- Added regression tests for shared day/night states and selected WCAG AA contrast pairs. Added the visual direction and reference sources to `docs/DESIGN_SYSTEM.md` and `docs/DESIGN_RESEARCH_AND_DIRECTION.md`.
- Research references reviewed: W3C WCAG 2.2 contrast criteria, W3C WAI contrast guidance, Material 3 colour roles and MDN contrast guidance.
- No content, routes, SEO metadata, support numbers, photographs, service-worker cache keys or privacy behaviour changed.
- Build, automated tests and real-browser visual QA in desktop/mobile and Day/Tonight Mode remain required before production deployment.

## Quiet Garden service-worker cache refresh · 17 December 2026

- The shared stylesheet is precached by the service worker. A palette-only CSS release therefore still requires a cache-name increment so existing visitors do not remain on the previous cached stylesheet.
- Incremented the service-worker cache from `aaramora-support-v34` to `aaramora-support-v35`. Updated source regression expectations in all tests that assert the cache version.
- This is a cache invalidation change only. The core precache routes and privacy/offline behaviour are unchanged.


## Production trust-panel contrast repair · 17 December 2026

- User-reported production screenshot still showed a dark-green homepage trust strip with unreadable trust-point labels and an apparently blank Trust Ledger CTA, despite the intended Quiet Garden palette in source.
- Added a final high-specificity, page-scoped CSS guard for the homepage trust panel. Day Mode explicitly sets warm-paper outer section, pale-sage panel, deep-pine heading, readable supporting copy, white trust-point chips with pine text, and a deep-green CTA with a forced white label. Tonight Mode explicitly retains warm forest surfaces, pale text and a readable eucalyptus CTA.
- Added narrow-screen single-column layout, wrapping trust chips, and a visible content-sized CTA.
- Advanced service-worker cache v35 → v36 and updated the cache-version assertions in the four existing site regression suites.
- GitHub source changes are committed, but production is NOT yet updated. Build, automated tests, visual review and a new Cloudflare deployment from the isolated release checkout remain required. Do not mark complete until the live homepage is visually checked in Day and Tonight modes on desktop and mobile.


## Stillwater Night theme refinement · 17 December 2026

- User requested a more peaceful, motivating and relaxing Tonight Mode across navigation, homepage and all pages.
- Research direction: dark mode is not a black/white inversion. Adopted warm pine-charcoal surfaces, warm ivory reading text, muted eucalyptus secondary text, desaturated botanical action green and restrained brass.
- Updated the final shared CSS layer with global page, navbar, mobile nav, homepage hero, pathway/discovery/support cards, controls, footer, trust panel, urgent states, focus, reduced-motion, high-contrast and forced-colors treatments.
- Added explicit role-based colours and hover/active states. Homepage photography retains its content with restrained brightness/saturation.
- Principal contrast calculations: #F1EEE4 on #171F1C = 14.48:1; #C5D0C4 on #171F1C = 10.56:1; #C5D0C4 on #202B25 = 9.20:1; #17251C on #A8C6AD = 8.61:1; #D7BE8A on #202B25 = 8.11:1. Palette calculations are not whole-site conformance.
- Updated cache v36 → v37 and cache-version assertions in four regression suites.
- Research references and design decisions are in docs/DESIGN_SYSTEM.md and docs/DESIGN_RESEARCH_AND_DIRECTION.md.
- Source changes require tests, build, production desktop/mobile visual review, and a verified v37 deployment before release is complete.


## Daybreak Garden theme refinement · 17 December 2026

- User requested a peaceful, motivating Day Mode across navbar, homepage and all pages.
- Research baseline: W3C WCAG 2.2 contrast minimum and practical guidance from W3C Design System, MDN and GOV.UK.
- New Daybreak Garden palette: parchment #F7F5EE, soft white #FFFEFA, pale eucalyptus #EEF2EA, deep pine ink #263B31, supporting text #56675C, forest actions #315B46, restrained brass #A77B2F and clay #985A4B.
- Shared CSS layer scopes all day refinements to body[data-theme="day"], leaving Stillwater Night independent. It covers header, support ribbon, nav active/hover, mobile menu, homepage hero, support/pathway/discovery/trust sections, common cards, controls, footer, urgent/draft states, focus, reduced motion, high contrast and forced-colours.
- Contrast spot checks: #263B31 on #F7F5EE = 10.8:1; #56675C on #F7F5EE = 5.7:1; #FFFFFF on #315B46 = 7.1:1; #294A37 on #E8EEE5 = 7.5:1; #80632F on #FFFEFA = 5.7:1. These are palette pair checks, not full WCAG conformance.
- Updated service worker cache v37 → v38 and four regression test assertions.
- Docs updated: docs/DESIGN_SYSTEM.md and docs/DESIGN_RESEARCH_AND_DIRECTION.md.
- Source commit requires CI, local build, live deployment and browser review on desktop/mobile in Day and Tonight modes before production acceptance.


## Stillwater Night final polish · 17 December 2026

A final refinement pass reduces visual noise and improves hierarchy: warm charcoal-green canvas with very subtle botanical ambient light, more consistent raised card surfaces, clearer ivory headings and eucalyptus copy, restrained brass eyebrow accents, calmer navigation spacing, and consistent mobile tap targets. Primary actions use a desaturated botanical green with dark text. Cards have subtle lift only on hover; reduced-motion users do not receive the lift. This is a visual refinement, not a therapeutic intervention or sleep aid. Preserve the WCAG contrast checks above and review all real rendered components.
- Final polish commit adds low-chroma ambient background, quieter surfaces, clearer navigation spacing, mobile tap targets and reduced-motion-safe card hover.
- Cache advanced v38 → v39; four cache regression assertions updated.


## Whole-site finish pass · 17 December 2026

Final shared CSS pass improves reading measure and line-height, heading rhythm, card shape consistency, media overflow safety, table and blockquote surfaces, anchor/keyboard scroll offsets, 44px primary control minimums, explicit focus indicators in both themes and reduced-motion behavior. Applied separately to Daybreak Garden and Stillwater Night without changing theme selection logic. This is a shared presentation layer, not a content or clinical review. Verify on representative short/long pages, mobile widths, forms, tables, accordions, high zoom, keyboard and screen reader.

Research baseline: WCAG 2.2 requires normal text contrast at least 4.5:1, large text 3:1, minimum target size 24x24 CSS px subject to exceptions, and visible keyboard focus. See https://www.w3.org/TR/WCAG22/ and https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html. Microsoft mental-health cognition guidance advises restrained, balanced colour, lower visual intensity and user choice: https://inclusive.microsoft.design/tools-and-activities/MentalHealthCards.pdf.
- Whole-site finish release advanced service-worker cache v39 → v40. Added a regression assertion for shared reading hierarchy, focus states, mobile controls and cache consistency.


## Stillwater Night contrast correction · 17 December 2026
- Reviewed the supplied production recording across the homepage, support hand-off, pathways, discovery cards, trust strip and footer in both themes.
- Fixed a visible contrast issue where section headings could retain dark foreground colours on dark forest section surfaces, especially the “Support from real people” heading.
- Added a final Tonight Mode cascade guard for ivory headings, eucalyptus body copy, differentiated section/card surfaces, links, form placeholders, focus rings and semantic warning/review panels.
- Refined the night palette to a warm forest-charcoal ladder. Daybreak Garden and theme-selection logic are unchanged.
- Advanced service-worker cache v40 → v41 and updated the four cache-version regression suites.
- CI and production visual review remain required. Palette checks do not establish whole-site WCAG conformance.


## Library real-image implementation · 17 December 2026
- Reviewed the supplied Library screenshot and the current `reading-library.html` image inventory. The six quick-browse cards were using four custom SVG illustrations, which read as placeholder artwork rather than a real reading collection.
- Replaced the six category-card visuals with actual publication assets: WHO's *Doing What Matters in Times of Stress*, *Attached* (Open Library edition OL25540563M), *Jnaneshwari* title page, *Capacity to Connect*, *Don Quixote* (Open Library edition OL7361001M), and a photograph of the La Trobe Reading Room.
- Open Library cover images link to the exact catalogue editions; the library photo carries Nathaniel Watson attribution and CC BY 3.0 credit.
- Enlarged the image stage, retained a consistent editorial card grid, and added a local fallback if a remote catalogue/photo image fails.
- Advanced the service-worker cache from v41 to v42.
- This is the first Library category-card pass, not the full image audit. The remaining SVG-based resource/shelf artwork and SVG illustrations on other routes still require classification and replacement. Do not claim the site-wide no-SVG-image acceptance criterion is complete yet.


## Authentic Library shelf covers · 17 December 2026
- Replaced eight SVG book-art placeholders in the relationship shelf with Open Library edition-cover URLs for *Attachment*, *Separation*, *Loss*, *Attachment in Adulthood*, *Handbook of Attachment*, *Attachment Theory in Practice*, *The Seven Principles for Making Marriage Work* and *Attached*.
- Replaced two generic portal-art thumbnails with existing real publication title-page images from OpenStax Psychology 2e and the Mental Health Continuum resource.
- Cover IDs were checked against Open Library edition records before use. Open Library recommends pointing public-facing cover image sources to its Covers API and linking back to the relevant catalogue record.
- Remaining Library portal/source placeholders still need real contextual photography; do not claim the full shelf image audit is complete.


## Website-wide SVG image audit · 17 December 2026
- Route HTML review found one remaining SVG file used as a photographic/illustrative image outside the Library: the 404 page's safe-corner artwork. Replaced it with a credited real photograph of a supportive counselling conversation, consistent with the Get Help context.
- Inline SVG footer brand marks and the check-in/yoga interaction diagrams were classified as interface/functional graphics, not photographic image assets. They remain pending a separate design decision because replacing an interaction diagram with a photo would remove its meaning.
- The Library still has SVG artwork on a number of portal/resource cards. The six top-level category cards and several named relationship-book covers have been upgraded, but the complete Library image audit remains open.


## Site-wide SVG retirement · 17 December 2026
- Audited the repository tree and found 42 SVG assets, plus inline SVGs in check-ins, yoga/breath and three relationship-page footer brand marks, and a favicon/manifest dependency.
- Removed SVG image use across all production routes. Existing first-party WebP photography now fills the check-in and breathing hero visual roles; the brand mark is a text glyph; the PWA icon uses a first-party WebP image.
- Updated service-worker cache v46 → v47 and revised the homepage, health-topic and reading-library regression tests.
- All 42 SVG asset files have been deleted from the repository. A final post-commit source scan and CI run are required before declaring the migration complete.

## Production browser QA automation · 17 December 2026

- Added `scripts/check-production-browser.mjs` and `.github/workflows/production-browser-qa.yml`.
- Chromium checks 21 production routes at 320, 375, 768, 1280 and 1440 CSS px; checks document title/H1 count, horizontal overflow, decoded images, first-party request failures, in-page anchor targets, and Daybreak/Stillwater toggle state and ARIA state.
- Enabled the live discoverability audit on pushes and manual workflow runs, in addition to its daily schedule.
- These are automated Chromium smoke tests, not full WCAG certification, real-device testing, human keyboard walkthrough, screen-reader sign-off, or clinician/cultural/legal review.

- Initial browser-workflow attempt on the GitHub ubuntu-26.04 image failed before test execution because Playwright 1.57.0 does not support that runner image. Pinned the job to ubuntu-24.04; the browser test itself had not run at the time of this note.

- First full Playwright run reached the live Tools route and exposed duplicate `id="tonight-toggle"` controls: the shared header toggle and the Tools-page in-content toggle. Updated the in-content ID and made both controls synchronise their theme and `aria-pressed` state. Added duplicate-ID detection and multi-control theme tests to the browser audit.

- The first rerun exposed a literal escaped newline in the new browser test, so the browser test stopped at JavaScript parsing before visiting production. Corrected the line break and expanded the test to exercise both theme controls on pages that contain more than one.

## Production image/CSP and deploy-build hardening · 17 December 2026

- The first production Chromium sweep showed that the deployed CSP did not allow the image hosts explicitly used by the current Reading Library: Open Library Covers and Wikimedia Commons (including its upload host). Added these exact hosts to `img-src`; existing Unsplash/Pexels allowances remain.
- The same run showed the production Worker still serves an older asset set: the live Reading Library attempted retired `/assets/home/*` paths, while the current `main` tree no longer contains an `assets/home/` directory and has newer first-party WebP covers. Treat this as a deployment/build mismatch, not as a reason to reintroduce retired images.
- Added `scripts/check-static-assets.mjs`, which scans the actual deployable output for local `assets/` references and fails when a referenced file is missing or escapes the output directory. The static build runs this check before Wrangler can publish.
- Added `.gitattributes` with LF checkout rules for shell scripts to prevent the Windows CRLF issue that previously broke `bash scripts/build-static-site.sh` under WSL.
- The content CI workflow now runs the full Cloudflare static build, including SVG and local-asset guards.
- Production browser QA and the live discoverability sweep now run on manual dispatch or schedule, not on every source push. This avoids comparing a new GitHub source commit with an older live deployment before the user deploys it.
- The Cloudflare production release is still pending a successful local build and an explicit Wrangler deploy from the user's authenticated machine. Rerun the manual browser and discoverability audits after deployment.

- Follow-up build guard check found two About-page film URLs still used deleted `*-v1.mp4` aliases. Updated both to the canonical `*-16x9.mp4` and `*-9x16.mp4` Git-tracked video files. The manifest already named the canonical files; the checker now treats its bare `assets/...` paths as root-relative manifest paths (while keeping `../assets` page-relative).

- The first asset-checker run uncovered a syntax error in a regex used to strip a leading slash. Replaced it with explicit string handling (`slice(1)`), avoiding regex escaping across the GitHub content API.


## Automated accessibility baseline · 17 December 2026

- Ran axe-core on the Cloudflare PR preview across 21 routes at 1365 × 900 CSS px, with WCAG 2.0/2.1/2.2 A/AA and best-practice rules. Four categories were reported: 245 contrast node instances (48 distinct color pairs, 20 routes), 9 label-content-name-mismatch nodes (Reading Library filters), 3 invalid `listitem` roles on homepage pathway anchors, and 2 heading-order nodes (Research and Offline pages).
- Highest-priority repeated contrast issue: shared support verification text #5d7166 on #e8efe7 at 4.46:1. Other findings include service metadata, Reading Library captions/count pill, relationship editorial labels, women's health labels and tool cards. See `docs/ACCESSIBILITY_AUDIT.md` for examples and remediation priorities.
- Automated results are not WCAG certification. Manual keyboard, zoom/reflow, screen-reader, mobile assistive technology and lived-experience review remain open. Re-run in both Day and Tonight themes after fixes.

## Live production QA follow-up · 17 December 2026

- Verified `main` at `cf674fe864f3f4567cfd198951966df99140ab6b`. Both GitHub workflows passed: Content checks and AARAMORA site checks. The content workflow ran 198 Python tests, built the Cloudflare static output, and verified 45 source files / 21 unique local asset references.
- Ran the live discoverability audit against the Cloudflare Worker: all 19 public routes returned HTML 200; 16 indexable pages and 3 noindex drafts; canonical URLs, metadata, sitemap, robots, homepage JSON-LD and `llms.txt` passed.
- Ran Chromium against 21 routes at 320, 375, 768, 1280 and 1440 CSS px (105 route/viewport navigations). No route-level title/H1, duplicate-ID, fragment-target or horizontal-overflow failures were observed; 22 Day/Tonight control checks passed. The initial repository browser harness timed out waiting for `networkidle` on Reading Library; the harness is being changed to wait for DOM readiness and to distinguish incomplete lazy images from completed broken images.
- The live Worker still serves retired `/assets/home/relaxation.webp` and `/assets/home/pathway-try.webp` paths (both HTTP 404). Current main no longer references those assets. Current first-party Reading Library WebP files checked directly return HTTP 200, confirming the Worker is serving a stale asset set until the current static build is deployed.
- Browser preview follow-up: current `covers.openlibrary.org` endpoints can legitimately redirect through `archive.org` to `*.us.archive.org` for cover images. Chromium exposed these as CSP violations in the PR preview. This is a current Open Library redirect chain, not a stale-bundle reference. Add only `https://archive.org` and `https://*.us.archive.org` to `img-src`; verify cover images in the preview before release.
- Current Reading Library source uses Wikimedia `Special:FilePath`, which redirects to `thumb.wikimedia.org`. The served CSP did not allow that redirect host, so Chromium reported a blocked image. The PR branch adds the verified `thumb.wikimedia.org` redirect host. It also adds `archive.org` and `*.us.archive.org` after confirming that current Open Library cover URLs can redirect through those hosts. The latest branch policy still requires a fresh preview image check before release.
- No Cloudflare production deployment was performed. The current main build is CI-validated; production deployment still requires the authenticated Wrangler environment and explicit authorization. Human keyboard, zoom, screen-reader, device, clinical, safeguarding, native-language, cultural and rights reviews remain open.
## Automated accessibility baseline · 17 December 2026

- Ran axe-core on the Cloudflare PR preview across 21 routes at 1365 × 900 CSS px, with WCAG 2.0/2.1/2.2 A/AA and best-practice rules. Four categories were reported: 245 contrast node instances (48 distinct color pairs, 20 routes), 9 label-content-name-mismatch nodes (Reading Library filters), 3 invalid `listitem` roles on homepage pathway anchors, and 2 heading-order nodes (Research and Offline pages).
- Highest-priority repeated contrast issue: shared support verification text #5d7166 on #e8efe7 at 4.46:1. Other findings include service metadata, Reading Library captions/count pill, relationship editorial labels, women's health labels and tool cards. See `docs/ACCESSIBILITY_AUDIT.md` for examples and remediation priorities.
- Automated results are not WCAG certification. Manual keyboard, zoom/reflow, screen-reader, mobile assistive technology and lived-experience review remain open. Re-run in both Day and Tonight themes after fixes.

## Original AARAMORA colour palette restored · 17 December 2026

- Restored the earlier warm ivory / forest-green Day Mode palette across shared styles: ivory `#F6F3EB`, soft white `#FFFEFA`, forest `#20483D`, deep ink `#203C34`, muted green `#53675D`, sage `#DFE9DE`, pale blue `#E2EBE9`, muted lilac `#E7E1EA`, warm clay `#EBD8CC`, and soft gold `#DDBA76`.
- Preserved page layouts, content, routes, imagery, controls, and semantic urgent/safety colours. Tonight Mode remains dark with light readable text.
- Updated the shared stylesheet and theme-colour metadata. Incremented the service-worker cache to `aaramora-support-v49` so existing visitors receive the new palette.
- This change is on `design/restore-original-aaramora-palette`; production is unchanged until reviewed, merged and deployed. Contrast and visual checks are still required in both Day and Tonight modes.

## Day / Tonight palette refinement · 17 December 2026

- Refined both modes as distinct tonal systems while retaining the warm ivory / forest brand identity.
- Day Mode: ivory `#F6F3EB`, soft white `#FFFEFA`, deep ink `#203C34`, forest actions `#20483D`, soft sage/blue/lilac/clay supporting surfaces.
- Tonight Mode: deep green-charcoal canvas `#172820`, layered surfaces `#20372D` / `#294337`, warm off-white text `#F1F0E8`, muted text `#C3D0C4`, soft sage primary actions `#B8D0B5` with dark text, restrained gold focus accent `#E3C18A`.
- Reserved gold for small accents/focus; kept urgent/crisis semantic colours distinct. Avoided pure black/white extremes, neon green, overuse of pastel panels and colour-only state indicators.
- Updated shared stylesheet and design system in PR #89. Build and automated test suite must be rerun after this refinement; manual Day/Tonight review remains required before merge/deploy.

## Distinct navigation and grid colour identity · 17 December 2026

- Clarified that navigation links and destination cards must not all share one green surface. Added restrained category identities: Get help = warm clay, Understand = sage, Tools = pale blue, Relationships = muted lilac, Library = parchment/gold, Trust = eucalyptus-grey.
- Added lower-luminance matching category colours for Tonight Mode. Homepage discovery cards and the two support choices echo their respective content category.
- Kept active-page indication, labels, focus outlines, urgent states and semantic status cues separate from decorative category colour.
- Verified the twelve nav text/background pairs in the authored palette at 6.06:1 to 9.31:1 contrast. This is a token-level calculation, not a full interface or WCAG audit.
- Mobile navigation stacks the same colour-coded destinations. CSS and design-system documentation updated on PR #89; no production deployment performed.
