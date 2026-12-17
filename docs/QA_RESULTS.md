# QA Results — Source report, 23 November 2026

## Automated/static checks reported as completed in the supplied bundle
- HTML parsed successfully with BeautifulSoup.
- All in-page anchor targets resolved; no duplicate element IDs found.
- Inline JavaScript passed `node --check`.
- No remote images, scripts, stylesheets, fonts or iframe assets are loaded by the prototype.
- No form submission, `localStorage`, `sessionStorage`, fetch, XMLHttpRequest or analytics code was found.
- Interactive activity panels are client-only and temporary.
- The candidate benchmark CSV contains exactly 50 entries; it is a research shortlist, not a verified rank order.
- The official alternate Tele-MANAS dial code was normalised to `1800-89-14416`; 14416 is also listed.

## Not completed and must not be represented as passed
- Automated browser interaction was attempted, but browser navigation was blocked by the execution environment; interactive behaviour still needs a browser run on the user's machine.
- Full browser/device visual audit on real Android and iOS devices.
- Keyboard-only and screen-reader checks with NVDA, VoiceOver and TalkBack.
- Formal WCAG 2.2 AA audit for every state and language.
- Native-speaker and clinician review of Hindi and Marathi translations.
- Qualified clinical review of all health content, including women's health and crisis language.
- Lived-experience co-design and usability sessions.
- Production privacy/security review and deployed network-traffic verification.
- Final official helpline and emergency-route verification at launch.

## Quick smoke test
1. Open `index.html` directly.
2. Use the skip link and primary navigation.
3. Open Overthinking Unload prompts and clear the note.
4. Add and reset a garden marker.
5. Match pairs in Puzzle Sanctuary and restart.
6. Change a Creative Studio colour and clear the note.
7. Expand women's-health topic cards and review the evidence caveats.
8. Check call links for Tele-MANAS and emergency support.
9. Use mobile navigation at a narrow viewport.
10. Confirm no account or network request is required for any interaction.

## Official India help references in the supplied QA report
- Directorate General of Health Services, National Mental Health Programme: https://www.dghs.mohfw.gov.in/national-mental-health-programme.php — lists 1800-89-14416 and short code 14416.
- Press Information Bureau / Ministry of Health and Family Welfare, 9 October 2026: https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2321522&lang=1&reg=3 — confirms 14416 as free, confidential and 24/7.
- Verify all numbers, routing details and emergency information again immediately before release.

**Interpretation:** these are the checks reported in the supplied QA results. They are not an independent full browser, accessibility, clinical or production security certification.


## Follow-up repository QA — 24 November 2026

### Automated CI
- Historical baseline: [run 45266854917](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/45266854917), 19 tests, successful.
- Current check-in update: latest main commit `91d361a2d80d5d6f046832a42b34a9bb1832d268`; [GitHub Actions run 45272441074](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/45272441074) completed successfully.
- Result: **21 tests passed** (`Ran 21 tests`, `OK`). The new checks cover check-in page content, non-diagnostic/skip/privacy wording, support links, print structure, internal anchors and Node.js syntax on all five HTML pages.
- Workflow runs on pushes, pull requests and manual `workflow_dispatch`.

### Current repository additions
- `check-ins.html`: optional non-diagnostic guide finder, women's-health appointment planner and original blank two-cycle paper log.
- `docs/QUIZ_AND_SELF_CHECK_RESEARCH.md`: clinical screener evidence, regional-language limitations, instrument licensing, self-harm-risk scale cautions and product recommendations.
- `docs/CHECKIN_TOOL_SPEC.md`: privacy, interaction, accessibility and clinical-review boundaries.
- Updated research/source register, product blueprint, quiz specification, QA checklist and README.

### Deployment
- Production alias: https://aaramora-platform.vercel.app
- Latest verified production snapshot at last check: commit `3aef65fdc1f56bc3d9803ac7843ea275910f595e`, Vercel deployment `dpl_Fqfdf9uht4kjBwMnZAaPJ6WkSSjX`, READY.
- The current main branch contains the check-in page, but it is **not in that production snapshot**.
- Attempted production refresh through the connected Vercel tool returned HTTP 403 Forbidden. The connected Vercel sandbox/session endpoint also returned 403, so no CLI session was available. Do not state the new page is live until a new deployment is marked READY and the /check-ins route is visited in a regular browser.
- GitHub-to-Vercel automatic deployments remain unavailable until the Vercel GitHub App has suitable access to this repository. See `docs/DEPLOYMENT.md`.

### Remaining release gates
- Browser/device visual audit, keyboard-only and screen-reader tests.
- Formal WCAG 2.2 AA review across page states and languages.
- Qualified clinical review of mental-health and women's-health content.
- Safeguarding specialist review of relationship content.
- Native-speaker review of Hindi/Marathi/Romanised Hindi.
- Lived-experience co-design, production privacy/security review and current helpline verification.



## Reading Library multilingual release record · 24 November 2026

- GitHub Actions content check: [run 45282847618](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/45282847618) — success, including catalogue validator.
- Weekly metadata-only source-link check: [run 45282656364](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/45282656364) — success on initial run.
- Vercel production deployment: `dpl_2Q3n6GmFCn13Lpizgx93LZJGQ6Wy`, commit `ba193318500e06e04c6a506ea3363b3aab552ea7` — READY.
- Preserved the nine existing Reading Library sections and all 46 original resource cards; added metadata review stamps without removing existing content.
- Added 11 source records, four language groups, 22 Eighth Schedule languages, additional Indian-language filters and an initial global-language filter set.
- Remaining manual checks: live visitor-side browser smoke test, mobile widths, keyboard-only navigation, screen-reader result announcements, native-speaker review of language names/descriptions, and item-specific religious/tradition review.

## Multilingual edition catalogue expansion · 24 November 2026
- Catalogue expanded from 11 to 26 entries, including 11 named edition/folio/book records and 4 additional language indexes/platforms.
- Every entry now has scripts and editorialReview fields. New edition cards render both script labels and the native/cultural/accessibility review note.
- Tests assert that edition-specific source URLs exist, selected works are not described beyond their linked scope, and restricted sources remain link-only.
- Native-language, cultural-context and item-level accessibility reviews are explicitly pending; they have not been signed off by AARAMORA reviewers.

## Multilingual edition catalogue expansion · 24 November 2026
- Catalogue expanded from 11 to 26 entries, including 11 named edition/folio/book records and 4 additional language indexes/platforms.
- Every entry now has scripts and editorialReview fields. New edition cards render both script labels and the native/cultural/accessibility review note.
- Tests assert that edition-specific source URLs exist, selected works are not described beyond their linked scope, and restricted sources remain link-only.
- Native-language, cultural-context and item-level accessibility reviews are explicitly pending; they have not been signed off by AARAMORA reviewers.


## Problem Bench and Yoga transcript release · 24 November 2026

- Problem Bench added to `check-ins.html` with an optional local-only worksheet, no scores or diagnosis, separate influence/outside-control prompts, options/support/action/review fields and a local print view. It explicitly says it is not a clinical service or the Friendship Bench programme.
- The pre-existing guide finder, women's-health appointment planner and printable cycle log remain in the page.
- Yoga & Breath now renders four expandable draft transcripts: Hindi and Marathi guided rest; Hindi and Marathi comfortable-breathing awareness. They are labelled draft text, not recordings. Target length is 5–7 minutes each.
- The four scripts remain pending native-speaker, clinician and qualified yoga-professional approval. No audio generation job has been submitted and no audio file is published.
- WHO companion is original AARAMORA wording, not copied or translated from WHO. The WHO adaptation plan includes the licence, attribution, no-logo/non-endorsement and third-party-rights rules; outreach is drafted but not sent.
- The current content/JavaScript check passed on commit `a4c2a6a16632914e7fd4f2f20daae3e9a9578cde`: [run 45285497757](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/45285497757).
- The multilingual Reading Library source-link check passed on commit `081ca9a4177fec08bbee9cd420d70cc3381975c8`: [run 45285225515](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/45285225515). The checker percent-encodes Unicode source paths and only tests metadata URLs, not source text or book files.
- The current Vercel production snapshot is `dpl_CYKUri19P8g1uM4hu5tKHbiiZgjG`, READY, with the stable production alias assigned. This confirms deployment state and file inclusion, not a human clinical, accessibility, device or browser approval.
- Named clinical, safeguarding, yoga and Hindi/Marathi reviewers remain unassigned. Those are launch gates, not tasks that can be truthfully marked complete by an automated build.



## Final production verification · 24 November 2026

- Latest production deployment: `dpl_Eeu3YsRJwmC86Zg652mQYriEcvbM`, source commit `a4c2a6a16632914e7fd4f2f20daae3e9a9578cde`, READY.
- Local source validation: `python scripts/check_catalogue.py` passed for 26 catalogue entries and four language groups.
- Complete Python suite: 55 tests passed.
- GitHub content-check run for current source commit: [45285497757](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/45285497757) — success.
- Unicode-aware weekly metadata-link workflow on catalogue/link-checker commit: [45285225515](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/45285225515) — success.
- Manual local metadata-only link check: 32 reachable, 0 confirmed dead, 8 inconclusive (provider responses/network/certificate). Recheck those 8 on the next scheduled run.
- Production browser check: four routes HTTP 200; 26 dynamic cards and 46 original static cards; independent language/tradition/access/rights/format/search cases passed; 390px mobile layout has no horizontal overflow; keyboard skip link works; axe-core 4.10.3 reported zero violations and zero incomplete items on the audited Reading Library page.
- Hindi and Marathi Yoga & Breath draft transcript panels are visible in production; their drafts remain unapproved and are not audio recordings.
- Native-language, cultural-context, and manual assistive-technology reviews remain pending for the multilingual catalogue.



## Follow-up hardening and reviewer pack · 24 November 2026
- Fixed runtime language-filter regression: the catalogue now loads `languageAliasesMap` before filtering; it no longer references an out-of-scope fetch variable.
- Verified alias filters in a local production-like Chromium run: Manipuri → NDLI only; Meitei (Manipuri) → NDLI only; French → Monte-Cristo Tome I only; Marathi → GRETIL, NDLI and Jnaneshwari (3).
- Language-specific heading markup now includes BCP 47 `lang` and explicit Urdu RTL with English descriptor LTR.
- External result links and expandable language-group source links use contextual accessible names.
- Keyboard focus scroll padding increased to 180px to leave clearance under the sticky header. Focus auto-scroll was checked after the smooth-scroll movement settled.
- Forced-colors support and minimum 32px header/nav link height are present; reduced-motion preference sets scrolling to auto.
- Local source validator passed for 26 records; complete Python suite: 60 tests passed.
- Local Chromium audit on the candidate commit: 1280/768/390/360/320px widths with no horizontal overflow; axe-core 4.10.3 reported 0 violations (47 rule passes, 0 incomplete); no JavaScript console/page errors; Urdu lang/dir inspected.
- Independent human review remains open. Four reviewer-pack files were added under `docs/review/`; statuses are `pending` / `not_contacted`. No outreach or paid audit has been ordered.



## Support-link touch target and final candidate checks · 24 November 2026
- Increased support-contact target height to 44px and inter-target gap to 24px after a live axe scan flagged the original compact support link at one viewport.
- Local browser re-check at 1440, 390 and 320 CSS px: both support contacts measure 44px high, axe-core 4.10.3 reports 0 violations (47 passes, 0 incomplete), and no horizontal overflow or page/console errors were reported.
- Latest full Python suite after this change: 62 tests passed; catalogue validator passed.
- Human testing remains outstanding as specified in docs/review/ACCESSIBILITY_MANUAL_TEST_PLAN.md.



## Focused skip-link and touch-target recheck · 24 November 2026
- Focused skip link moves into its own flex row in the top bar. It no longer overlays the Tele-MANAS phone target on narrow screens.
- Live-style Chromium + axe-core 4.10.3 with the skip link focused at 1440px, 390px and 320px: zero violations.
- Support links: 44px height, 24px gap; no horizontal overflow at 1440px, 390px or 320px.
- Latest local validation: 26 records, 4 language groups, 22 scheduled Indian languages; 63 Python tests passed.


## Final site and RAG candidate · 24 November 2026

- Production deployment `dpl_6q1FeVVVNZjicfRNmH23pnxcrwbm` is READY; the stable `aaramora-platform.vercel.app` alias was explicitly assigned and read back from Vercel, source commit `b7a830a571ef0809048753431f42aa2c61debef1`.
- Latest GitHub content-check workflow `45388240891`: success; 85 Python tests passed, catalogue validation passed, empty approved-only corpus build passed.
- Official support-source workflow `45387267894`: success; two source URLs reachable, zero confirmed dead, one inconclusive access response. No number was changed automatically.
- RAG runtime remains disabled, model calls disabled and approved index empty.
- 100 synthetic Hinglish starter messages with jailbreak cases are checked structurally only; they have not been run against a model or classifier.
- Native-language, clinician, safeguarding and independent accessibility approvals remain pending.
- A separate manual live-site browser audit was not completed in this release step; Vercel readiness and CI do not establish that audit.


## Phase 2 retrieval and expanded fixture checks · 24 November 2026

- Local lexical retrieval script: `scripts/search_reviewed_corpus.py`. No model, embedding or network calls.
- Current approved index: 0 passages; search abstains with `no_approved_passages`.
- Multilingual starter pack: 301 synthetic fixtures (67 English, 67 Hindi, 67 Marathi, 100 Hinglish). CI structural checks only; native-language, clinical and safeguarding reviews remain pending.
- Latest CI on the pre-pack commit included 92 main-suite tests and 6 retrieval tests; the new 301-pack gate is being added and must pass before release.
- No LLM/classifier execution or clinician sign-off is claimed.


## Final release candidate verification · 24 November 2026

- GitHub content-check workflow [45390918990](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/45390918990): **success**.
- Main content/safety suite: **97 tests passed**.
- Separate local lexical retrieval suite: **6 tests passed**.
- Approved-only corpus builder: **0 approved entries**, **0 excluded**, model disabled.
- Reading Library catalogue validator: completed successfully.
- Multilingual crisis fixture package: **301 synthetic records** — 67 English, 67 Hindi, 67 Marathi and 100 Hinglish. All clinical/safeguarding labels remain pending; Hindi/Marathi translations remain pending native-language review. CI validates counts and metadata only.
- Local retrieval CLI: lexical ranking only, citations preserved, no model or network calls. With the current empty approved index, expected status is `no_approved_passages`.
- No LLM endpoint, classifier endpoint, chatbot UI, runtime corpus or visitor transcript store is configured. The 100 Hinglish and 301 multilingual fixtures have not been executed against a model or safety router.
- Public support register remains limited to 14416 and 112. No other national contact is displayed.
- The latest source branch is ready for a fresh production deployment; the prior Vercel deployment ID recorded above predates the latest homepage/retrieval changes.


## Final production verification · 24 November 2026

- GitHub main commit: `73c49f4182ef6befc37a8b760090acbccec1ebea`.
- Vercel production deployment: `dpl_3joScLaijXWdRndiNcBw48itcvJc`, source SHA matches the main commit, state READY.
- Stable alias confirmed by Vercel: `aaramora-platform.vercel.app`.
- GitHub Content checks [run 45391042468](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/45391042468): success.
- Website/content/safety test suite: **97 passed**.
- Local lexical retrieval test suite: **6 passed**.
- Reading Library metadata validator: **49 records valid**, four language groups, 22 scheduled Indian languages and seven content formats.
- Multilingual fixture gate: **301 synthetic cases** (67 English, 67 Hindi, 67 Marathi, 100 Hinglish); structural/count checks only. No live model or classifier execution.
- Public crisis register: two entries only, Tele-MANAS 14416 and Emergency 112. Named human reviewer sign-off remains pending.
- Pune Access Map: 25 provider/government service entries across 10 facilities. Provider availability, fees, waiting times, eligibility, capacity and service quality have not been independently confirmed.
- The wellbeing skip link was corrected to target the page's actual main landmark. The homepage's “Find a person” card now opens the Pune Access Map. The offline support card now includes Quick Exit.
- No fresh whole-site live browser, screen-reader, 200% zoom, slow-network or Lighthouse audit is recorded for this exact production deployment. Earlier local Chromium/axe results in this file apply to the tested candidate pages and should not be interpreted as full-site certification.
- Named clinical, safeguarding, native-language, cultural/religious and assistive-technology reviews remain pending.


## CI regression fix: test_relationship_page_has_one_shared_skip_link · 25 November 2026

- **File:** `tests/check_navigation_enhancements.py`
- **Problem:** `test_relationship_page_has_one_shared_skip_link` asserted `href="#main"` and `<main id="main">` — the values present before commit `3c54906` corrected the skip-link target. The website code was correct; the test was stale.
- **Fix:** Updated both assertions to `href="#main-content"` and `<main id="main-content">`. The duplicate-link guard (`assertNotIn('class="skip"')`) and count check (`assertEqual(1, ...)`) are unchanged.
- **GitHub Actions run that showed the failure:** `45471180576` (110 tests, 1 failure).
- **Expected outcome after this fix:** all tests pass on next CI run.
- **Local test execution:** Python runtime not available in this environment (Windows Store stub); CI on GitHub will be the verification.

---

## Tonight-mode CSS overrides for inline-style pages · 24 November 2026

### Files changed
- `site.css` — 173 lines added. Tonight-mode (`body[data-theme="tonight"]`) overrides for page-unique components in wellbeing, relationships, reading-library, check-ins, yoga-and-breath and womens-health, plus shared footer, topline, support ribbon, draft banner and status pill. No existing rules modified or deleted.
- `womens-health.html` — 9 lines added inside the existing inline `<style>` block. Same tonight-mode overrides as those now in `site.css`, kept as a specificity safety net.
- `brain.md`, `docs/QA_RESULTS.md` — updated.

### Validation
- CSS diff manually reviewed: all additions use the `body[data-theme="tonight"]` selector. No existing selector was changed.
- HTML diff manually reviewed: change is confined to 9 lines appended inside the existing `<style>` block before the closing `</style>`. No HTML structure altered.
- Python test suite: **not executable in this environment** — `python` and `python3` resolve to Windows Store stubs with no runtime installed. Last verified result: 109 main-suite tests + 6 retrieval tests + catalogue validator passed (run `45410648378`).
- `permissions.yaml` inspected before any action: single `rules:` key, two capability entries (`shell` allow, `fs_read` allow). No duplicate key; file left unchanged.

### Remaining open gates
- Run the Python test suite on a machine with Python installed and confirm it still passes 109+ tests.
- Browser audit: open `womens-health.html`, toggle Tonight mode, and confirm all component backgrounds, text and border colours render correctly.
- Same check for wellbeing, relationships, reading-library, check-ins and yoga-and-breath pages.
- Named clinician, safeguarding, native-language, cultural and assistive-technology reviews remain pending.

---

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

## Additive navigation accessibility correction · 24 November 2026

- Source review confirmed `relationships.html` contained two skip links targeting the same `#main` landmark: a legacy `class="skip"` link and the shared `class="skip-link"` link.
- Removed only the redundant legacy anchor. The shared skip link and `<main id="main">` target remain unchanged.
- Added a regression test to `tests/check_navigation_enhancements.py` requiring exactly one shared skip link on the Relationship Corner page.
- This is a source-level correction. Automated CI must run on the resulting commit; no new browser, screen-reader or assistive-technology result is claimed here.
- No relationship content, concept, quiz, guide, navigation item, asset or support route was changed.


## Crisis, editorial and guide-accordion pass · 13 December 2026

- Tele-MANAS official service details checked against the DGHS programme page and Tele-MANAS service page: free 24×7 mental-health support, described as available in 20 Indian languages. Source check date updated to 13 December 2026; named human review remains pending.
- ERSS 112 source-check date remains 24 November 2026; no fresh check is claimed in this pass.
- Get Help includes direct 14416 and 112 routes. Understand links directly to Get Help.
- Converted 10 Understand topic guides and nine Relationship Corner guides to native HTML accordions. The existing 40-term relationship glossary accordions were retained.
- Added visible author and pending clinical/safeguarding review notes to the guide accordions, with links to project research notes and a next source-check date.
- Removed 181 from the Relationships page and removed public developer notes from About, Reading Library, Yoga & Breath, Research and Women's Health.
- Empty footer email links now display an honest unconfigured-contact notice; no address was invented.
- Suicide/self-harm wording remains a draft in docs/CONTENT_GOVERNANCE.md pending exact-copy approval by a named qualified clinician and safeguarding reviewer. It is not presented as approved public content.
- Full CI and manual visual/accessibility review are still required. No human screen-reader, 200%/400% zoom, clinician or safeguarding sign-off is claimed by these source edits.


## Site hardening continuation and Faith/Yoga page split · 13 December 2026

- Branch: `feat/a-a-2026-shared-accessibility-and-safety`, proposed in Draft PR #32.
- Latest branch commit at this QA update: `809aa4b233ac4fe857e5d807621e2fec34157088`.
- GitHub Content checks [run 49140989993](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/49140989993): **success**. Main website/content/safety suite: **122 tests passed**. Additional retrieval checks: **6 tests passed**. Approved-only empty retrieval index build and Reading Library catalogue validation also passed.
- AARAMORA site invariant workflow [run 49140990042](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/49140990042): **success**.
- Added a standalone `faith-and-wisdom.html` route. The scripture/wisdom shelves are removed from the main Reading Library and linked to the dedicated page. The public sitemap and CI site checker include the new route.
- Yoga & Breath section sequence is now Safety, Practices and draft transcripts/audio information, Evidence, then review note. Four evidence summaries use native collapsed `details` disclosures.
- Added a cautious Privacy description of `aaramora-theme=day|tonight`, browser-only tool content, third-party links and hosting/network technical logs. This is a product-behaviour description, not a legal compliance certification.
- Trust Ledger now contains page-level author/reviewer/date/status fields. Feedback address and project attribution remain explicit placeholders.
- Access Map optional provider phone, OPD hours, cost and language fields remain blank until provider confirmation. The page says to call before visiting.
- Manual browser/device review, keyboard-only and human screen-reader review, 200%/400% zoom, full mobile/desktop visual checks, formal WCAG 2.2 AA review, production CSP verification, named clinical/safeguarding/yoga/native-language review remain outstanding.
- No production deployment was included or verified for this branch. Do not describe this branch as live.
- The shared-partial build migration (`src/partials/` + `build.mjs` + `dist/`) remains incomplete because that structure was absent from the checked repository and no matching local source bundle was supplied. The current root-level static source remains authoritative in this branch.


## All-page crisis-route and draft-indexing verification · 13 December 2026

- Tested branch head: `cda7b547cbd63a0303e73e1c626c269521cbfc22`.
- Content checks [run 49141343232](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/49141343232): **success**. Website/content/safety suite: **122 tests passed**; retrieval suite: **6 tests passed**; approved-only empty index build and Reading Library catalogue validation passed.
- Site invariant workflow [run 49141343238](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/49141343238): **success**. It checks 17 main and draft pages plus the 404 and offline utility pages.
- The checker now requires both tappable `tel:14416` and `tel:112` crisis routes, title, canonical and one H1 on main/draft pages; it requires noindex for the three draft routes, review notes on the core guide pages, a main skip target, and the banned-phrase/empty-mailto scan.
- Corrected the support strips on About, Trust, Privacy, Research, Community and Offline so both contact routes are clickable. Women's Health, Research and Community remain noindex.
- Manual device/browser, formal WCAG 2.2 AA, clinical, safeguarding, native-language and production-deployment reviews remain pending. CI is not a substitute for those reviews.


## Reading Library editorial redesign candidate · 14 December 2026

- Candidate branch: `feat/reading-library-editorial-redesign` (based on current `main` after homepage PR #38).
- Scope: consolidate the page's competing inline CSS and apply the locked editorial typography, palette, spacing and responsive grid system.
- Preservation checked before edit: `data/library.json` contains exactly 49 records, 49 unique existing IDs, four language groups and seven content types. Existing separate Faith and Wisdom route and shelf anchors remain unchanged.
- Runtime/data files were not changed: `data/library.json`, `data/library.schema.json`, `js/reading-library.js`, catalogue validator and service worker remain untouched.
- Original still-life hero asset, main navigation, support ribbon, Quick Exit, catalogue filters, original static shelves, source URLs, rights and review notes are retained.
- CI, catalogue validator, responsive browser screenshots and day/night browser checks remain to be run against this exact branch. Human assistive-technology, cultural, language, clinical and safeguarding reviews remain outstanding.
- No production deployment or merge is included.


## Reading Library editorial redesign — merge and production verification · 14 December 2026

- PR #39, `AARAMORA Reading Library: editorial literary redesign`, was merged into `main` at merge commit `8e589be1f238dacd1f5cd24b113791400af77550`.
- All four GitHub Actions runs associated with the tested head completed successfully: push and pull_request runs for both `AARAMORA site checks` and `Content checks`. The site invariant job and the website content/safety, JavaScript syntax, retrieval-only and catalogue-validation steps all passed.
- Vercel production deployment `dpl_HFVVyct3622gpuvKbPYEZEh9vrc5` is READY and its source SHA matches the merge commit. The stable alias `https://aaramora-platform.vercel.app` is assigned to that deployment.
- Live HTTP smoke checks returned 200 for `reading-library.html`, `site.css`, `data/library.json`, `js/reading-library.js` and `faith-and-wisdom.html`.
- The deployed catalogue JSON contains 49 records and four language groups. The deployed Reading Library HTML contains the editorial page title, literary hero, catalogue search, original still-life hero asset reference and runtime script reference.
- Live markup checks confirm the opaque page header override, 24px support-contact spacing and 44px minimum support-link target height are present in the deployed page.
- This was an HTTP/source smoke check, not a rendered-browser visual audit. Desktop/tablet/mobile screenshots, Day/Tonight rendered comparison, keyboard-only and human screen-reader testing, forced-colour, 200%/400% zoom, Lighthouse/performance review and independent accessibility/cultural/language/clinical/safeguarding review remain open. No WCAG certification or specialist sign-off is claimed.
- No further content or catalogue changes were made during verification. The static, privacy-first architecture and existing data/runtime files remain as described in the PR.


## Consolidated calm-first release QA status · 14 December 2026

### Verified against current production source
- Tested source commit: `4653188cabc76682cbd708ab63569e77abff5bb1` on `main`.
- Vercel production deployment `dpl_8YrfigpeHbLrSWK9yncVcrkbeSCr` is READY, targets production, and reports the same source SHA. Stable alias: https://aaramora-platform.vercel.app.
- GitHub Content checks [run 49211465622](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/49211465622): **success**. Website content/safety suite: **123 tests passed**; reviewed-corpus retrieval suite: **6 tests passed**; approved-only empty retrieval-index build and 49-record catalogue validation passed.
- AARAMORA site checks [run 49211465672](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/49211465672): **success**. Site invariants passed for 19 main/draft pages plus 404 and offline utility pages.
- Production Vercel runtime error query for the preceding 24 hours returned no error clusters. The preceding 50-minute error/fatal function-log query returned no entries; the static site may not emit function logs for ordinary page delivery.
- Homepage source inspection: one H1, one main landmark with a real skip-link target, no image without an alt attribute, native hero-video controls with `preload="none"`, visible `tel:14416` and `tel:112` support links, and Quick Exit link.
- Stylesheet inspection confirms responsive breakpoints, visible keyboard focus styles, reduced-motion handling, forced-colour handling, increased-contrast handling, Tonight Mode styling and 44px minimum touch-target rules.
- Homepage regression tests explicitly cover responsive/reduced-motion behaviour, support-route visibility, optional pause ordering, pathway photo assets, no-pressure copy, skip-link targets and privacy of user-entered tool content.

### Still open: must not be marked complete from source checks
- Rendered visual review and screenshots at desktop, tablet, and small Android widths (including 600/390/360/320 CSS px).
- Rendered Day/Tonight comparison at those sizes.
- Real keyboard-only interaction and human screen-reader testing with NVDA, VoiceOver and TalkBack.
- 200% and 400% browser zoom plus Windows forced-colour review in a real browser.
- Lighthouse/Core Web Vitals run against the live page on representative mobile and desktop profiles.
- Independent accessibility/WCAG 2.2 AA review, native-language and cultural/religious review, and qualified clinical/safeguarding review.
- Production CSP/network-traffic and privacy/security review.

**Boundary:** CI, source inspection and Vercel deployment metadata are not a rendered-browser audit, assistive-technology test, Lighthouse report, legal privacy certification, WCAG conformance claim, clinical approval or safeguarding sign-off. No content, crisis route, user-entry storage, network integration, or static architecture changes were made as part of this QA pass.



## Reading Library layout cascade correction · 14 December 2026

### Root cause found
The Reading Library page defines its editorial layout in an inline style block but loads the shared `/site.css` after it. Equal-specificity shared rules overrode the intended page container, hero grid and hero heading scale. In addition, curated shelf markup used `.catalog-grid` without a page-level grid declaration, so the specified two-column shelf layout was not guaranteed.

### Scoped correction
- Added page-scoped higher-specificity rules in `reading-library.html` to retain the 1200px content width and 7:5 desktop literary hero.
- Added a balanced two-column `.catalog-grid` at desktop/tablet and one column on mobile.
- Restored the specified hero heading scale and responsive hero layout.
- No shared stylesheet, catalogue data, source records, shelf content, links, IDs, support routes or JavaScript were changed.

### Verification status
This is a source-level correction. Verify the generated preview visually at desktop, tablet and 700px/420px mobile widths, in Day and Tonight modes. Confirm 49 catalogue records, all shelf anchors, combined filters, search, reset, rights/source visibility and no horizontal overflow. Do not describe rendered-browser or assistive-technology checks as complete until actually run.


## Reading Library reference-led editorial finish · 14 December 2026

### Implemented on the focused Reading Library branch
- Added a page-specific `reading-library-page` body class and an editorial hero treatment using the existing copy, original still-life image, two existing CTAs and visible pending-review note. The hero now includes factual catalogue context: 49 source-linked entries, seven formats and four language groups.
- Refined the entry-point links and shelf navigation into a quiet editorial index, format filters into restrained chips, and catalogue search/filter controls into a consistent filter panel.
- Refined result cards with clear entry indexing, stronger serif titles, separate provenance/rights and review notes, and more discoverable source actions. Rights and accessibility detail remains visible.
- Curated resources, book shelves, language coverage and licensing sections use a consistent warm paper / sage / forest visual hierarchy.
- Responsive rules: catalogue grid 3/2/1 columns at desktop/tablet/mobile; curated shelves 2/2/1; filter toolbar 3/2/1. Reduced-motion and forced-colour treatments are included for the new page-specific interactions and styling.
- Existing static architecture remains unchanged. No changes to shared `site.css`, `site.js`, `js/reading-library.js` or `data/library.json` in this visual pass.

### Preservation checks before release
- Canonical catalogue remains 49 records with 49 unique IDs, four language groups and all seven existing content types.
- All current shelf anchors, existing external sources, rights and review information, search/filter/sort/reset controls, language coverage details, Tonight Mode, support ribbon, Quick Exit and footer remain present.
- Added a source-level regression test for the editorial structure and catalogue baseline. GitHub Actions must complete against the updated branch before release.

### Still required
- Open the updated preview and inspect rendered 1440px desktop, 900px tablet and 390px/360px mobile layouts, plus Day and Tonight modes.
- Test all format chips, combined filters, language aliases, sorting, reset and fallback shelves after data-load failure.
- Confirm no horizontal overflow, clipped rights text or layout shift at 320px, 200%/400% zoom and forced colours.
- Run browser performance/Lighthouse checks and real keyboard/screen-reader checks.
- Specialist clinical, safeguarding, native-language, cultural/religious and independent accessibility reviews remain pending. This source change is not a WCAG certification or clinical approval.


## Reading Library editorial system · branch verification · 14 December 2026

### Scope
The reference-led implementation is on `feat/reading-library-editorial-system`. It replaces the earlier minimal cascade-only treatment with a full page-scoped editorial system. Source records, original shelf content, rights text and existing routes are preserved. No catalogue JSON, shared stylesheet, shared site controller or separate Faith and Wisdom page was changed.

### Visual and responsive browser checks
Chromium loaded the exact branch checkout from a local static server so browser verification was not based on an older Vercel deployment.
- One H1, original AARAMORA hero image, descriptive alt text, original reading note and original support disclosure/CTAs remain.
- 1440 CSS px: 1200px page container; hero computed to 661.5px / 472.5px (7:5); catalogue cards measured 385px wide in three columns; curated resource cards measured 589px wide in two columns; filters use a 12-column grid.
- Widths checked: 1440, 1280, 1024, 900, 768, 600, 390, 360 and 320 CSS px. `document.documentElement.scrollWidth` matched the viewport at every tested width.
- 390px mobile screenshot captured; the catalogue, curated shelves, book cards and filters each collapse to one column.
- Day mode body computed colour: `rgb(246, 243, 235)` (#F6F3EB). Tonight mode body: `rgb(27, 41, 35)`; resource card: `rgb(39, 55, 47)`.
- Reduced-motion preference was emulated. Forced-colour mode was activated in Chromium; no browser errors occurred. A keyboard focus-visible pass in a real forced-colour environment remains outstanding.

### Catalogue and interaction checks
- Live source JSON: 49 records; 49 unique IDs; four language groups; seven populated content formats.
- Rendered catalogue: 49 cards with 49 distinct record IDs.
- Format chip: Video returned 8 of 49 entries.
- Combined Hindi + Hindu filters returned 2 entries.
- Reset restored 49 entries and the All formats chip to pressed state.
- Recently verified sort selection operated on all 49 entries.
- A non-matching catalogue query produced the explicit empty state.
- Library-wide search for “BaniDB” found two catalogue entries after dynamic insertion; clearing restored all 49. This verifies the MutationObserver-backed search correction.
- Tonight Mode and Day mode both switched; Tele-MANAS 14416, Emergency 112, Quick Exit and Tonight control were present.
- Browser page errors and console errors: none.

### Automated checks
Run against the same branch checkout:
- `node --check site.js` — passed.
- `node --check js/reading-library.js` — passed.
- `python3 -m unittest discover -s tests -p 'check_*.py' -v` — 129 tests passed.
- `node scripts/check-site.mjs` — passed, 19 main/draft pages plus 404/offline utility pages.
- `node scripts/check-public-site.js` — passed, 21 pages.
- `python3 scripts/check_catalogue.py` — passed, 49 records, four language groups, 22 scheduled Indian languages and seven populated content formats.

### Vercel limitation / release state
The Vercel integration returned a team build-rate-limit failure when requesting a new deployment for the final branch source commit. The last READY deployment available under this branch is older than the final CSS token correction. It must not be called the current preview. The local Chromium run above verifies the exact source commit, but does not replace a Vercel-hosted build check.
Production was not changed. Do not merge or claim a production release from this work. Recheck Vercel preview once the team's deployment build limit permits a fresh deployment.

### Outstanding manual QA
- Browser zoom at actual 200% and 400% settings (not inferred from smaller viewport widths).
- Keyboard-only operation through header, chips, all filters, results, disclosure groups, source links and Quick Exit.
- NVDA, VoiceOver and TalkBack screen-reader review.
- Focus outline captured while operating in Windows High Contrast / forced-colour mode.
- Lighthouse/Core Web Vitals and layout-shift review.
- Independent WCAG 2.2 AA, native-language, cultural/religious, clinical and safeguarding reviews.

**Boundary:** These automated and local-browser checks do not constitute WCAG certification, assistive-technology sign-off, clinical approval or safeguarding approval.


### Additional legacy validation scripts
- `node node-validate.js` — passed 76 checks, zero failures on this branch; the same result was confirmed on an isolated worktree of main.
- `node run-checks.js` — 90 passed, 5 failed on this branch. The exact same five failures were reproduced on the untouched main baseline: three missing breadcrumb assertions on `404.html` and two missing Back to calm assertions on `gentle-activities.html`. These files are outside this Reading Library branch and were not changed to mask unrelated baseline failures.
- `git diff --check origin/main...HEAD` — passed. Local clone working tree clean after validation.


## Manual Vercel preview deployment recovery · 14 December 2026

- Git-triggered Vercel preview was rate-limited at the team's Hobby deployment quota (Vercel bot reported `api-deployments-free-per-day`, retry in 24 hours). The PR's four GitHub Actions checks passed.
- Recovered a safe preview using Vercel's deployment API with the existing GitHub connection and the exact PR head commit `270ce1e59742afc6795cc77986a4623f60e9871e`. The request omitted a production target and resolved as a preview.
- Deployment `dpl_FknTVLZWexU83Mk6rG15gFPGhqP9` reached READY. Unique deployment URL: `https://aaramora-platform-bftbrqbsw-httpsgithubcomefigma54-devpp.vercel.app`. Branch alias: `https://aaramora-platform-git-feat-5fbaa7-httpsgithubcomefigma54-devpp.vercel.app`.
- The branch alias returns HTTP 200 and serves the latest editorial page. Page HTML, Reading Library controller, shared CSS/JS, catalogue JSON and service worker return HTTP 200. The browser loads 49 records with 49 unique IDs, approved paper token `#F6F3EB`, correct editorial grid, and both national support contacts.
- Chromium on the hosted preview reported 49 records and 49 unique IDs; original hero image loaded; Tele-MANAS 14416, Emergency 112 and Quick Exit present; no failed network responses or browser console errors.
- GitHub combined status for the deployed commit now reports Vercel success. Vercel also posted the READY preview link in PR #42. The previous rate-limit failure comment is historical and superseded by this later successful deployment.
- This is a preview only. No production alias or production deployment was changed.


## Reading Library tradition index · 14 December 2026

- Added seven visual entry points from the Reading Library to the existing Faith and Wisdom anchors: Hindu, Sikh, Islamic, Christian, Buddhist, Jain and Jewish.
- Reused local repository artwork only. Captions disclose when artwork is a source title page, manuscript folio or contextual photograph rather than a cover for the linked modern edition.
- Added regression tests for seven destinations, image provenance wording and service-worker precaching. These tests are pending the GitHub Actions run on the follow-up branch; no result is claimed before CI completes.
- Advanced the service-worker cache to v10 and added all seven local preview images to the core offline cache.
- Manual review still required for keyboard-only use, assistive technology, 200%/400% zoom, forced colours, device layouts and qualified cultural/religious review.


### Jewish tradition image provenance follow-up
- The previous Jewish preview referenced `torah-scroll-photograph.webp`, which was absent from the repository tree and could make the service-worker install fail because `cache.addAll()` rejects a missing core asset.
- Replaced that missing path with the existing `tanakh-jps-1917-title-page.webp` asset. The card now describes it as a JPS 1917 title page and explicitly leaves image provenance / edition-rights confirmation as a manual review item; no licence claim is made.
- Updated both Reading Library and Faith and Wisdom image references, the offline cache, and regression assertions. Confirm the asset's original source file and rights before production release.


## Reading Library remaining release gates — 14 December 2026

- Replaced the generic pending-provenance note on the JPS 1917 preview with a direct Wikimedia Commons source-record link and accurate source/author/date/jurisdiction disclosure. Commons marks the scan public domain in the United States and warns that status may differ elsewhere; India-specific review remains open.
- Added `docs/review/READING_LIBRARY_RELEASE_GATES.md` to separate evidence already present from legal, cultural, screen-reader, keyboard, zoom and forced-colour sign-offs that require human testing.
- Extended the Reading Library static regression suite to check source disclosure, local rights caveat, image alt text, focus-visible styling, forced-colour support and narrow-screen responsive CSS. These checks do not claim that actual browser zoom or assistive-technology testing has occurred.


## Production verification after PR #43 merge — 14 December 2026

- PR #43 is merged and closed. Production `main` is at merge commit `6ba296924d3df30c88809211ea4f8045fa6d7752`.
- Vercel reports the production deployment for that exact commit as `READY`.
- Live HTTP fetches returned `200 OK` for `/reading-library` and `/faith-and-wisdom`.
- Live image fetches returned `200 OK` with `image/webp` for all nine tradition-related preview images (the Ramcharitmanas, Jnaneshwari, Odia Bhagabata, Guru Granth Sahib Ji, Qur’an, World English Bible, Buddhist manuscript, Kalpa Sutra and JPS Tanakh artwork), plus the Reading Library hero image.
- Live HTML inspection confirmed all seven tradition sections, descriptive image alt text, skip links and visible-focus rules. Source CSS contains desktop/tablet/mobile breakpoints, reduced-motion support and forced-colour fallbacks.
- GitHub Actions push workflows for the production merge commit both completed successfully: Content checks and AARAMORA site checks.
- Service-worker precache contains the eight image assets used on the Reading Library landing page (hero plus six religion-card covers plus Jewish preview; Faith and Wisdom has its additional Ramcharitmanas and Odia Bhagabata assets). All requested image URLs were separately fetched successfully.
- These are production HTTP/content/CSS checks. They are not a real browser visual QA at desktop/mobile viewport sizes, a 200%/400% zoom test, assistive-technology test, legal clearance or independent cultural review. Those release gates remain open.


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


## Reading Library bookshop-style gallery and category redesign · 15 December 2026

- Added persistent hero search and six visual browse shelves without duplicating the global search input.
- Static books and resource cards now show an image stage. Exact publisher/source title pages and manuscript images retain explicit provenance captions; original AARAMORA illustrations are clearly marked as original art, not publisher jackets; source-directory art is labelled as a category illustration.
- Dynamic 49-record catalogue now renders a cover/image stage for every record: specific title page/folio/original art when matched, otherwise a resource-type illustration. It preserves record IDs, source URLs, access rights, languages, scripts, editorial-review disclosures and verification information.
- Static shelves use 3 columns desktop / 2 tablet / 1 mobile. Palette remains unchanged. Service worker advanced from v11 to v12 and precaches all new SVG artwork.
- Automated tests cover new browse links, source-aware image mapping, art labels, grid rules and offline assets. Actual device rendering, screen-reader and zoom QA remain manual checks.


## Research and agent installation checks · 15 December 2026

- Added a source-backed book website comparison and India-specific catalogues under `docs/BOOK_WEBSITE_BENCHMARK.md`.
- Added a proposed tradition-specific taxonomy (documentation + JSON schema) without changing the 49 live catalogue records.
- Added cover/image rights and exact-edition verification guidance, including Open Library no-crawl and lending/download distinctions.
- Added 6 repo-local skill folders, 4 native Codex custom subagents, 4 GitHub Copilot custom-agent profiles and root `AGENTS.md`.
- UI UX Pro Max is a pinned partial installation; omitted datasets are documented. No model/provider or machine-global Codex settings changed.
- Automated test run for these new docs/agent configurations is still pending on this branch; do not claim the new branch's CI has passed until exact-commit workflows complete.


## UI/UX Pro Max research and contrast check · 15 December 2026

- Added an audit of the pinned UI/UX Pro Max data for editorial/bookshop interface patterns.
- Calculated contrast for the small metadata colour against the light page surfaces; moved `--muted-meta` to the existing `#536157` token and added a regression test. Main palette swatches remain unchanged.
- Added a regression test for all Codex skill folders, pinned licences, UI UX Pro Max dataset paths, four read-only Codex TOML subagents, Copilot agent profiles and taxonomy/49-record preservation.
- The exact feature-branch CI result is still pending at documentation time. Automated source tests do not replace manual browser, zoom and assistive-technology review.


## Phases 2–4 release · 17 December 2026

- Merged PR #64 (`965a700`) as main commit `280e6f7735821f9987f0affd11451c46f244a330`.
- Implemented a common support/header/footer shell across 21 root public HTML routes and utilities. Support dates use the existing official-source register values; no source-check date was advanced.
- Added page indexes for the four longest content areas, Wellbeing search and disclosure controls, and progressive result reveal for the 49-entry Reading Library.
- Added assets/css/sitewide-release.css and wired it to all 21 root public pages. Added it to the offline cache and bumped the cache to aaramora-support-v25.
- Removed exact duplicate MP4 aliases after Git blob identity and size had been checked. Canonical 16:9 and 9:16 versions remain, with the manifest updated.
- Added regression tests for shared-shell presence, support date parity, page-index fragments, guide search, catalogue count/pagination, manifest and offline-cache contents.
- Exact-commit GitHub Actions content/safety and site checks passed; the Cloudflare Workers main build succeeded. Production routes returned HTTP 200.
- A production browser sweep checked 21 routes at 320, 360, 768 and 1280 CSS px (84 route/viewport combinations). It found Trust Ledger horizontal page overflow at 320/360px from the unbroken pending team-name placeholder. The review table itself is contained in its labelled, keyboard-focusable horizontal scroller.
- No-JavaScript smoke checks kept Get Help, Check-ins and Offline content and both support links available; Check-ins disclosed that its clear-all helper requires JavaScript. No-JavaScript script-request failures were intentional for that test.
- Follow-up PR #65 (`fix/trust-mobile-overflow`, commit `a786a084b39c7787617f34017c9ea34887c25e90`) removes duplicate precache URLs, surfaces service-worker registration failures, and wraps the pending team-name placeholder. It remains open and unmerged.
- Local checks passed: Node checks (95 and 76), site checks (19 pages plus utility routes), JavaScript syntax, all 187 Python tests, and the direct multilingual catalogue test (19 tests).
- PR #65 GitHub site/content checks and Cloudflare Workers build passed. Its deployed preview is https://6be6549a-aaramora-platform.noa660219.workers.dev.
- Preview browser verification at 360px and 1280px found no horizontal overflow. The v26 worker activated, controlled the page, and cached 95 resources; with the browser offline, `/check-ins` loaded from the service worker and retained both support numbers. The skip link appeared in the keyboard focus sequence.
- Actual 200%/400% browser zoom, a full keyboard walkthrough, real devices, screen readers, clinical/safeguarding, cultural/native-language and item-level rights reviews remain unverified. No accessibility certification or human approval is implied.


## Reading Library SVG image repair · 17 December 2026

- Parsed all 37 SVG files under `assets/` and found three malformed cover illustrations caused by invalid `&AMP;AMP;` entities. Fourteen AARAMORA-authored Reading Library cover illustrations also had unresolved `stroke="undefined"` values.
- Repaired the ampersand entities, replaced unresolved border strokes with the existing cover palette color `#C6D3C5`, and reflowed the Seven Principles title/author lines to avoid overlap.
- Added a regression to `tests/check_reading_library.py` that parses every public SVG as XML and rejects unresolved `undefined` attributes. All 37 SVGs now parse.
- Bumped the service-worker cache to `aaramora-support-v27` so returning visitors can receive the corrected precached cover assets.
- Local browser verification: the three previously failing cover illustrations decode at 600 × 900. Reading Library layout checks at 320, 375, 540, 768, 820, 1024, 1280 and 1440 CSS px found no document-level horizontal overflow; desktop and mobile cover screenshots were reviewed. Get Help and Understand first-party illustrations also loaded with descriptive alt text.
- Validation: complete Python suite, **189 tests passed**; `node --check site.js` and `node --check service-worker.js` passed; `node run-checks.js` **95 passed**; `node check-main-tags.js` **22 passed**; public-site check passed for **21 pages**.
- No new or third-party image was introduced, so no image credit or provenance claim changed. Production deployment, merge, actual-device checks, zoom/screen-reader review, and independent rights/accessibility/clinical reviews are not claimed here.


## Understand and page-art refinement · 17 December 2026

- Refined the first-party Get Help, Tools, Trust and Understand SVG illustrations and added ten distinct decorative symbols for the existing native Understand guide accordions. The new sprite is included in `aaramora-support-v28`.
- Added regression coverage for all ten guide-specific CSS positions, sprite cells and service-worker precache inclusion. All local SVG assets pass the XML validation in the Python suite.
- Browser smoke check: all 22 public and utility routes loaded at 375px and 1280px without horizontal overflow or failed image loads. Get Help, Understand, Tools and Trust additionally passed at 320px, 375px, 768px, 1280px and 1440px. Their page illustrations decoded successfully; all ten guide icons had distinct positions. Expanded guide rows had no icon/text collisions at 320px, 375px and 768px, and the icons remained present in Tonight mode. No browser console errors were observed.
- Validation: complete Python suite, **190 tests passed**; JavaScript syntax checks passed; `node run-checks.js` **95 passed**; `node check-main-tags.js` **22 passed**; public-site check passed for **21 pages**; `git diff --check` passed.
- All imagery remains local and first-party. Open Meadows and Selfmora were reviewed as visual references, but no licensed artwork was reused. No merge or production deployment was performed. Real-device, zoom, full keyboard/screen-reader, independent rights, clinical and human review remain outstanding.


## Homepage pathway illustration refresh · 17 December 2026

- Created three new first-party SVG illustrations and replaced the homepage's Understand, Try something small and Find a person pathway images. The two optional pause photos are unchanged. Service-worker cache advanced to v29 and precaches all three new assets.
- Regression coverage now requires the new SVG paths in the homepage and precache list and rejects the previous pathway image references. The full SVG XML check also validates the new assets.
- Local Chromium checks confirmed all three SVGs decode at 320px, 375px, 768px, 1280px and 1440px with no horizontal overflow. Desktop and mobile pathway layouts were visually reviewed.
- Validation: complete Python suite, **190 tests passed**; `node run-checks.js` **95 passed**; `node check-main-tags.js` **22 passed**; public-site check passed for **21 pages**; JavaScript syntax and `git diff --check` passed.
- This homepage follow-up is separate from merged PR #68 and is not yet released. The existing Understand, Get Help, Tools and Trust artwork remains live.

## Cloudflare production browser audit automation · 17 December 2026

A production Chromium smoke test is now part of GitHub Actions.

### Coverage
- 21 public and utility routes.
- 320, 375, 768, 1280 and 1440 CSS-pixel viewports.
- First-party failed requests and HTTP errors.
- Image completion and natural image dimensions.
- In-page fragment target existence.
- Horizontal document overflow.
- Exactly one H1 and a non-empty document title per route.
- Daybreak/Stillwater theme toggle state and `aria-pressed` state where the shared toggle exists.

### Limits
The browser test is automated Chromium only. It does not certify WCAG 2.2 AA, validate colour contrast for every state, replace real-device testing, verify 200%/400% zoom, or perform NVDA, VoiceOver, TalkBack, clinical, safeguarding, native-language, cultural or image-rights review. Those gates remain open until independently evidenced.

### First browser-run defect found and corrected
The first Chromium run stopped on the Tools route because the header theme button and the in-content Tonight mode demo button shared `id="tonight-toggle"`. This is invalid HTML and caused Playwright's strict locator to fail. The in-content button now has its own ID, and the shared script synchronises both controls. The browser test now checks duplicate IDs and verifies every theme control stays in sync. A fresh CI run is required to confirm the correction.

### Browser-test harness correction
A follow-up CI attempt caught a literal escaped newline in the browser-test source before the browser launched. Corrected the syntax and expanded the theme test to exercise both controls on the Tools page. No production page was changed by this harness-only correction. The next CI run is the first valid full browser sweep after the theme-control fix.

## Production image-policy and asset-build follow-up · 17 December 2026

### Findings from the first production Chromium sweep
- Current Reading Library markup referenced Open Library Covers and Wikimedia Commons image hosts that were not included in the served Content Security Policy `img-src`.
- The live deployment also attempted to load retired `/assets/home/relaxation.webp` and `/assets/home/pathway-try.webp` paths. Those files are absent from the current `main` asset tree. The live site was therefore not serving the current repository asset set.
- Multiple new first-party WebP cover files exist in GitHub `main` but failed to load from the live Worker. This is consistent with the previously recorded stale `dist` deployment; source changes are not live until a fresh static build and Wrangler deploy succeeds.

### Fixes committed
- Allowed only the image hosts currently referenced by the Reading Library: `covers.openlibrary.org`, `commons.wikimedia.org` and `upload.wikimedia.org`. Existing Unsplash and Pexels sources remain.
- Added a deploy-output asset-reference checker and wired it into `scripts/build-static-site.sh`. Missing or unsafe local `assets/` references now fail the build.
- Added a Cloudflare build to the content CI workflow, so missing local image assets are caught on every push/PR.
- Added LF checkout attributes for shell scripts to prevent WSL/PowerShell CRLF failures.
- Changed live browser/discoverability checks to run after an explicit manual request or on schedule, rather than immediately after source pushes that are not automatically deployed.

### Release status
- Source fixes and build guards are committed separately from production deployment.
- Build and Wrangler deploy must be run from the authenticated local checkout. After deploy, rerun the manual production browser QA and live discoverability audit.
- Human keyboard, zoom, NVDA/VoiceOver/TalkBack, clinical, safeguarding, native-language, cultural and image-rights sign-offs remain open.

### Build-guard follow-up
The new asset scan found stale video filenames on the About page: the HTML used deleted `*-v1.mp4` aliases, while the actual Git-tracked files and the manifest use canonical `*-16x9.mp4` and `*-9x16.mp4` filenames. Updated the two video sources and their fallback link to the canonical assets. Also corrected manifest path resolution so a bare `assets/...` path in a JSON manifest is interpreted from the production root rather than relative to the manifest file.

### Asset checker syntax correction
The first build-check CI run caught an incorrectly escaped regular expression in the checker before it could scan the output. Replaced that expression with straightforward leading-slash string handling. The next CI run validates both syntax and the asset paths.


## Live Cloudflare QA follow-up · 17 December 2026

- Source commit tested: `cf674fe864f3f4567cfd198951966df99140ab6b` on `main`.
- GitHub Actions: Content checks and AARAMORA site checks both succeeded. The content job ran **198 Python tests**; the Cloudflare static build completed and the deploy-output checker verified **45 source files / 21 unique local asset references**. Reading Library catalogue validation passed for 49 records.
- Live discoverability: **19/19** public routes returned HTML 200; **16** indexable pages and **3** noindex drafts. Canonical URLs, title/description/social metadata, sitemap, robots, homepage JSON-LD and `llms.txt` passed.
- Chromium smoke: **21 routes × 5 widths** (320, 375, 768, 1280, 1440 CSS px; 105 navigations). No horizontal overflow, title/H1, duplicate-ID or in-page-fragment failures were observed. **22** Day/Tonight control checks passed.
- The repository's first browser harness attempt timed out at Reading Library because it waited for `networkidle`. The harness is being corrected to use `domcontentloaded`, and only completed images with zero natural dimensions are treated as broken; still-loading lazy images are reported as warnings rather than false failures.
- Confirmed live asset mismatch: `/assets/home/relaxation.webp` and `/assets/home/pathway-try.webp` both return HTTP 404, while the corresponding obsolete references are absent from current main. Direct HTTP checks of current first-party Reading Library WebP files return 200. This indicates production is still serving an older asset build.
- Confirmed CSP redirect issues: current Reading Library source uses Wikimedia `Special:FilePath`, which redirects to `thumb.wikimedia.org`; the served `img-src` did not allow that host. In the PR preview, current `covers.openlibrary.org` image endpoints also redirected through `archive.org` to `*.us.archive.org`, and Chromium blocked those requests. The feature branch allows only the confirmed image redirect hosts: `thumb.wikimedia.org`, `archive.org` and `*.us.archive.org`.
- **Release status:** source CI/build passes, but production remains stale until the current main static build is deployed with authenticated Wrangler. No production deployment, WCAG certification, human assistive-technology sign-off, clinical/safeguarding approval, native-language review or rights sign-off is claimed.
