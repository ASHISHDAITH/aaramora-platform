# AARAMORA Platform

A privacy-first mental-wellbeing and women's-health information and help-navigation platform for India.

**Experience principle:** You do not have to figure everything out today.

This repository contains the AARAMORA static website prototype and the supporting research, visual design, content, safety and QA materials.

## Run the website

Open `index.html` in a modern browser, or run:

```bash
python -m http.server 8000
```

Then visit http://localhost:8000.

No npm install, database, account, remote fonts, analytics, AI API or backend is required for this prototype.

## Visual direction

The site follows the Sandhya paper-and-forest palette with Kiran’s restrained turmeric glow, an opaque sticky header, clear support navigation and calm editorial page layouts. Real, credited Pexels photography is used for selected page-level visuals and entry pathways; original SVGs remain for functional symbols, diagrams and utility fallback artwork. The versioned brand film is served from first-party repository assets and is not loaded from a mutable CDN branch.

See [docs/DESIGN_SYSTEM.md](docs/DESIGN_SYSTEM.md) for color tokens, typography, responsive rules, image credits and video behavior.

## Included experience

- Calm first-visit welcome, optional entry pathways and the fictional Kiran/firefly visual guide.
- India human-support routes, optional pause prompts and low-stimulation Night Help.
- Overthinking Unload, Little Garden, untimed Puzzle Sanctuary, Creative Studio and Safe Corner.
- Mental wellbeing guides covering depression, anxiety, panic, acute stress surges, trauma-related distress, rumination, sleep, burnout, grief and OCD-related experiences.
- Yoga & Breath guide with four study-specific evidence summaries, optional low-intensity practices, safety boundaries and four expandable Hindi/Marathi transcript drafts; no audio has been recorded, and native-language, clinical and qualified yoga-professional review remain pending.
- Relationships corner with 40 searchable concepts, three optional non-diagnostic reflections, a non-scored safety check and practical guidance for different sides of a relationship cycle.
- Check-ins page with a non-scored guide finder, local-only Problem Bench worksheet (not therapy or a clinical service), on-page women's-health appointment planner and printable original two-cycle symptom log.
- Women's-health corner with eight topic areas and the shared “how it may feel / what may help / when to seek support” structure.
- Expanded Reading Library with 49 linked catalogue records across books, videos, audiobooks, audio, articles, blogs and images, alongside the original static shelves. It covers mental-health workbooks, relationships and attachment learning, Hindu/Sikh/Islamic/Christian/Buddhist/Jain sources, regional-language literature, public-domain classics and scholarly discovery indexes. Client-side filters combine format, language, tradition, access, rights and reading level without sending queries to a server.
- Resource shelf and future community concept (not a live forum).

## Research and design materials

- `docs/ORIGINAL_RESEARCH_BRIEF.md` — original product concept, candidate sites, feature ideas, sitemap and roadmap.
- `docs/PRODUCT_BLUEPRINT.md` — product role, journeys, scope, governance and roadmap.
- `docs/DESIGN_RESEARCH_AND_DIRECTION.md` and `docs/DESIGN_SYSTEM.md` — design rationale and UI rules.
- `docs/EXPERIENCE_MAP.md` — visitor journeys and information architecture.
- `docs/WOMENS_HEALTH_RESEARCH.md` — women's-health research and review boundaries.
- `docs/MENTAL_WELLBEING_AND_WOMENS_HEALTH_RESEARCH.md` — mental and women's-health source register and evidence caveats.
- `docs/RELATIONSHIPS_RESEARCH.md` and `docs/RELATIONSHIP_CONCEPT_CONTENT_MAP.md` — relationship research and 40-concept glossary map.
- `docs/RELATIONSHIP_QUIZ_SPEC.md` — three reflection tools, safety check, privacy and review gates.
- `docs/HEALTH_TOPIC_CONTENT_STANDARD.md` — shared authoring rules for all health topics.
- `docs/YOGA_AND_BREATH_EVIDENCE.md` — yoga reviews, Friendship Bench and HAP trial notes, WHO licensing, safety and evidence-label rules.
- `docs/YOGA_AND_BREATH_AUDIO_SCRIPTS.md` — four original Hindi/Marathi guided-rest and comfortable-breathing transcript drafts; not approved, recorded or published audio.
- `docs/RESEARCH_SOURCES.md` — source and licensing register.
- `docs/QA_CHECKLIST.md`, `docs/QA_RESULTS.md` and `docs/VALIDATION_NOTES.md` — quality gates, completed checks and remaining reviews.
- `docs/SEO_AEO_GEO_STRATEGY.md` — discoverability policy, structured data, daily checks and webmaster follow-up.
- `docs/PROBLEM_BENCH_SPEC.md` — implementation, safety and human-delivered-evidence boundaries for the Problem Bench worksheet.\n- `docs/WHO_STRESS_GUIDE_ADAPTATION.md` and `docs/WHO_OUTREACH_DRAFT.md` — original companion draft, WHO adaptation rules and an enquiry letter that has not been sent.\n- `docs/CONTENT_GOVERNANCE.md` and `docs/CORRECTIONS_LOG.md` — roles, correction process, suicide-related editorial rules and scheduled source review.\n- `data/service-links.json` — official India support-route register with source, owner and review dates.\n- `docs/DEPLOYMENT.md` — Cloudflare production hosting, release history and verification notes.
- `docs/AARAMORA_BRAND_FILM_ASSETS.md` — export manifest, verified file hashes and committed media paths.
- `tests/check_relationships.py`, `tests/check_health_topics.py`, `tests/check_reading_library.py` and `tests/check_multilingual_catalogue.py` — automated static content, safety, source-rights and multilingual catalogue checks.
- `scripts/check_catalogue.py` validates catalogue record structure and required source/rights/review fields; `scripts/check_library_links.py` checks metadata URLs without downloading books.
- `research/benchmark50.csv` — 50-site benchmark candidate list (not a verified rank order).
- `research/mental-health-website-benchmark-report.md` and `research/visual-report.html` — research and visual concept report.
- `assets/` — original Healing Garden, Safe Corner and Thought River SVG illustrations.
- `CONTRIBUTING.md`, `SECURITY.md` and `SAFETY.md` — contribution, privacy and safety rules.

## Product and safety boundaries

This is an early **information and help-navigation prototype**, not therapy, diagnosis, prescribing, telemedicine or emergency response. It cannot promise trauma relief. Activities are optional; the prototype has no accounts, server-side health data, analytics, AI calls or persistent private journals.

Relationship reflection prompts are custom and unvalidated, not attachment-style or relationship diagnoses. The safety check is not a validated abuse risk assessment. Relationship-safety content requires review by a qualified clinician and safeguarding specialist. Each mental-health, relationship and women's-health topic follows a shared how-it-may-feel / what-may-help / when-to-seek-support structure. Health copy requires qualified clinical and native-language review before public release. Crisis resources must be rechecked against official sources at launch. Community remains a future concept until moderation, safeguarding, escalation and privacy operations are in place.

## Privacy

Never commit real user messages, journals, screening answers, health records, participant data, API keys or credentials. Use synthetic fixtures. Never send personal health data to free-tier AI APIs.


## Reading library and copyright rules
- `reading-library.html` provides legal read/download links for explicitly licensed open resources, sacred-text source institutions, public-domain classics, open-access catalogues, publisher/library access to copyrighted relationship books, and title-specific reuse notes.
- `docs/READING_LIBRARY_EXPANSION.md` records the additional workbooks, repositories, scriptures, regional-language sources, edition-level rights, Pexels hero-image credit and catalogue maintenance rules.
- The GitHub source reference for OpenStax is `openstax/OpenStaxOnTheGo`; its repository AGPL licence covers software, while the book asset has its own source licence. The current official OpenStax site is the preferred download source.
- Never bypass DRM, paywalls, private repository permissions, borrowing controls or import copyrighted book copies without permission. A free-to-read page is not automatically a reusable/downloadable file.
- A public GitHub repository or its root licence does not automatically license every bundled third-party book, image or dataset.

- `reading-library.html` also lists focused Noba attachment/relationship modules and a downloadable *Psychology of Human Relations* PDF.
- OpenStax Psychology 2e is linked under its current CC BY-NC-SA 4.0 terms. Its current preface prohibits LLM/AI ingestion without OpenStax's permission. SuttaCentral also asks that its content not be scraped or used to build generative-AI datasets; AARAMORA links to its editions rather than copying them.


## Automated checks
GitHub Actions runs `python -m unittest discover -s tests -p 'check_*.py' -v` on pushes and pull requests. A separate daily discoverability audit checks unique titles/descriptions, canonical URLs, social metadata, JSON-LD, the sitemap, draft noindex rules and `llms.txt`. The static Cloudflare build publishes `llms.txt` at the site root. The scheduled workflow checks all public production routes and deployed metadata once daily; it does not claim rankings, indexing or AI citations. The checks cover core page routes, wellbeing content structure, women's-health consistency, all 40 relationship concepts, optional quiz/privacy requirements, Problem Bench privacy and print boundaries, support links, internal anchors and inline JavaScript syntax on the six site pages. A separate weekly workflow checks official support-source URLs without downloading their page bodies.


## Brand film

The first AARAMORA six-scene brand-film exports are reviewed and committed in Git:
- `assets/brand-film/aaramora-master-16x9.mp4` — 16:9 website master.
- `assets/brand-film/aaramora-instagram-9x16.mp4` — 9:16 Instagram edit.

The supplied `CLEAN_NO_ADDED_AUDIO` file is byte-identical to the landscape master and still contains AAC audio, so it is not a separate silent export. The homepage player uses the landscape master and offers the vertical edit as a separate link. See [the export manifest](docs/AARAMORA_BRAND_FILM_ASSETS.md).

## Live deployment

**Production URL:** https://aaramora-platform.noa660219.workers.dev

**Hosting:** Cloudflare Workers Builds + Workers Static Assets  
**Worker:** `aaramora-platform`  
**Production branch:** `main`

The Cloudflare dashboard confirms a successful production deployment (Build `#3371d0b9`) and an enabled public `workers.dev` URL. The static site is generated into `dist/` by `scripts/build-static-site.sh` and published from the root `wrangler.jsonc` configuration. Vercel is retained as a fallback and is no longer the canonical production host. No custom domain or DNS change is required for the public Worker URL.

The current change updates canonical URLs, Open Graph/Twitter metadata, `robots.txt`, `sitemap.xml` and the canonical-host test to this verified Worker hostname. A follow-up Worker build is required after this metadata change merges. See [Cloudflare deployment notes](docs/CLOUDFLARE_WORKERS_STATIC_HOSTING.md) and [deployment history](docs/DEPLOYMENT.md).

## Current verification

The latest Reading Library content/safety suite passed 68 tests on the final tested code snapshot ([run 45297318096](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/45297318096)). It includes the existing site content/route/JavaScript checks, the Reading Library preservation and rights checks, multilingual catalogue tests, and `scripts/check_catalogue.py`. The latest metadata-only source-link audit passed on [run 45297178014](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/45297178014): 77 URLs checked, 61 reachable, 0 confirmed dead and 16 inconclusive due to provider-side 403/503 blocks, timeouts or a certificate-verification issue. The workflow runs on every push and pull request; see the [GitHub Actions history](https://github.com/ASHISHDAITH/aaramora-platform/actions) for the current run. This is not a browser, screen-reader, clinical or production security certification.

The current production deployment is live at the URL above. A final browser smoke test from a normal visitor session is still required. Deployment does not constitute clinical, safeguarding, accessibility or security approval.


## Multilingual reading catalogue

- `data/library.json` is the reviewed metadata source for the multilingual discovery cards. It contains titles, language tags, source links, access models, rights notes, accessibility metadata and verification dates. It does not contain third-party book text or scans.
- `data/library.schema.json` describes the catalogue record structure and required fields.
- The Reading Library includes filters for language, tradition, access, rights status, reading level and format. Every record displays a source check date and a next-review date.
- Language filters include all 22 Eighth Schedule languages, an expandable set of additional Indian languages, a selected set of global languages, and classical text languages. The language list is a discovery starting point, not a complete census of India's or the world's languages.
- The NDLI entry points to the portal's own language facets. NDLI says downloads depend on the content provider and that it aggregates resources from source institutions. Heritage Scripture Server and GRETIL entries carry their distinct script/edition and scholarly-use notes; BaniDB is linked without copying or integrating Gurbani data.
- The catalogue now contains 49 records, including 15 edition-specific or language-index additions and 23 new multi-format discovery records in Hindi, Marathi, Bengali, Punjabi, Urdu, Odia, Tamil, Gujarati, Kannada, Malayalam, Arabic, French, German, Spanish and Portuguese. Each edition has territory/item-specific rights notes and a visible editorial-review status.
- Native-language, cultural-context and accessibility review are currently pending for catalogue entries. A source-page check is not a native-speaker, legal or religious-context approval.
- GitHub Actions validates metadata on pushes and checks catalogue source links weekly. The link checker uses HEAD/range requests only and does not retrieve book contents.

- The additional set comprises 11 named text editions/folios and 4 source indexes/platforms. The source list distinguishes original-language editions from a selected page/part and from broader discovery catalogues.


### Final live check · 24 November 2026
- Latest production deploy: `dpl_8QYy1Fe94fctdBhqX3pT1mTRhiVw`, READY on `67d7b29`.
- 49 catalogue records, 46 original static cards retained. The category filter supports seven types: books, videos, audiobooks, audio, articles, blogs and images.
- Metadata-only source-link audit: 77 URLs checked, 61 reachable, 0 confirmed dead and 16 inconclusive because providers blocked or timed out automated requests. Inconclusive does not mean dead.
- Native-language, religious/cultural-context and manual screen-reader reviews remain pending.


### Independent review and sign-off pack
- `docs/review/REVIEWER_PACK.md`: assignment requirements and sign-off forms for native-language, cultural/religious, rights and accessibility reviews.
- `docs/review/REVIEW_REGISTER.csv`: one row per catalogue record, with required specialist roles and `not_contacted` status.
- `docs/review/ACCESSIBILITY_MANUAL_TEST_PLAN.md`: NVDA, VoiceOver, TalkBack, keyboard, 320 CSS px/400% zoom, forced-colors and reduced-motion test plan.
- `docs/review/OUTREACH_DRAFTS.md`: unsubmitted academic, cultural and accessibility outreach messages.
- No reviewer or institution has yet accepted a review; all independent human-review fields remain pending. The public contacts are referral leads, not endorsements.


- The Tele-MANAS 14416 and Emergency 112 support links have a 44px minimum height and 24px separation to improve touch-target size; this is covered by a regression test.


### Final keyboard and support-contact checks
- Focused skip link moves into its own top-bar row and no longer obscures Tele-MANAS or Emergency controls.
- Tele-MANAS 14416 and Emergency 112 links are 44px high with 24px separation.
- The final repository content/safety suite passed 68 tests and the catalogue validator passed on commit `bdf30fa9c9af5987889ddb908345feaf96c7609a`.
- axe-core 4.10.3: zero violations and zero incomplete findings at 1440px, 390px and 320px, both with the skip link unfocused and focused.


### Multi-format Reading Library update · 24 November 2026
- Original static reading shelves and 46 original resource cards remain present.
- The source catalogue now has 49 records: 26 original multilingual records and 23 additional discoveries.
- Format filters classify books, videos, audiobooks, general audio, articles, blogs and images. Format can be combined with language, tradition, access, rights, level and file-format filters.
- YouTube and audio-platform content links remain at the creator/provider. The project does not copy protected media or scrape full content.
- Rights are recorded per source or item. The exact OpenStax Psychology edition is CC BY 4.0; this does not change the separate Psychology 2e restrictions already recorded.
- All native-language, cultural/religious-context and manual accessibility review fields remain pending.
- Full source list and licence notes: `docs/READING_MEDIA_EXPANSION.md`.


### Final Reading Library corrections · 24 November 2026
- The media taxonomy distinguishes `Audio` (recitations, podcasts, guided audio) from `Audiobook` (narrated book editions).
- Project Gutenberg's official Audio Books page is included as a discovery source with a US-only public-domain caveat.
- The hero uses original AARAMORA artwork committed at `assets/reading-library-book-still-life.webp`; the credited Pexels image remains a separate image-discovery record.
- The OpenStax Psychology item records that the publisher's preface separately requires OpenStax's permission before LLM/generative-AI ingestion, despite CC BY 4.0 attribution terms.
- The source audit on the 49-entry catalogue checked 77 URLs: 61 reachable, 0 confirmed dead, 16 inconclusive. Automated provider blocks and timeouts are not described as broken links.
- Native-language, religious/cultural-context, legal and manual assistive-technology reviews remain pending; no independent sign-off is claimed.


### Follow-up fixes completed · 24 November 2026
- "Audio" and "Audiobook" are separate filters. Recitations, podcasts and guided recordings are tagged Audio; full narrated book editions are tagged Audiobook.
- Project Gutenberg's official Audio Books collection is linked with a United States-only public-domain caveat.
- The hero uses an original locally hosted WebP at `assets/reading-library-book-still-life.webp`; the Esra Erdem Pexels photograph remains separately attributed in image discovery, not used as the hero.
- The OpenStax Psychology entry records that the publisher requires OpenStax's permission for LLM/generative-AI ingestion, separately from its CC BY 4.0 attribution licence.
- The catalogue still links to providers and creators; it does not bypass paywalls/DRM or re-host protected books, articles, video or audio.
- Native-language, religious/cultural-context, rights and manual assistive-technology review remain pending; automated tests do not replace those reviews.


### Safety-first homepage and access redesign · 24 November 2026

- Homepage shortened to five main sections, with four primary navigation items: Get help now, Understand, Tools and Trust.
- Public support contacts are limited to Tele-MANAS **14416** and Emergency **112**, each accompanied by an official-source check date. Alternate numbers and 181 were removed from the public service register pending named human review.
- A Pune access directory lists 25 service entries across 10 provider/government facilities. Listings link to official pages and map searches. They are source-checked entries, not live confirmation of access, appointments, fees, quality or eligibility.
- Women's-health information is on its own page marked draft pending qualified clinician review. The research spotlight is separate and marked review pending. The community plan is explicitly a future concept, not an active forum.
- Tools include Tonight mode, a browser-only safety-plan worksheet, copyable Words Library messages and a print-ready Appointment Bridge. Reset clears generated summaries; no form content is uploaded or persisted by AARAMORA.
- Crisis/support page is cached by the service worker after the first online visit. A separate offline support fallback is included.
- Homepage illustrations, styles, film and images are served from the AARAMORA deployment. The film uses fixed versioned `v1` repository paths. No analytics or third-party tracking scripts are installed.
- Open Graph previews, favicon, manifest, robots.txt and sitemap are included. Hindi and Marathi crisis copy remains labelled draft; no `hreflang` claim is made before translation review.
- Manual clinician, native-language, cultural and assistive-technology reviews remain open. No fresh screen-reader, 200% zoom, slow-network or Lighthouse audit is claimed in this release record.

**Production URL:** https://aaramora-platform.vercel.app  
**Current source commit:** `73c49f4182ef6befc37a8b760090acbccec1ebea`  
**Vercel latest deployment:** `dpl_3joScLaijXWdRndiNcBw48itcvJc` · `READY`


## RAG assistant status · 24 November 2026

The AARAMORA Guide is a future, disabled feature. There is no chatbot UI, model endpoint, conversation storage or public generation. The source-controlled prompt v2 is a review draft; the English crisis response is also a draft and must not be deployed before named clinician and safeguarding approval.

- `docs/RAG_CHATBOT_IMPLEMENTATION.md` records the staged rollout and release gates.
- `docs/rag/SYSTEM_PROMPT_V2.md` contains the prompt draft; deterministic pre-generation crisis handling remains an application responsibility.
- `docs/rag/CRISIS_TEMPLATE_REVIEW_DRAFT.md` is for clinician/safeguarding review only.
- `docs/RAG_INGESTION_POLICY.md` and `data/rag-ingestion-policy.json` implement default-deny source rights.
- `data/rag-corpus-manifest.json` is empty. Draft health pages are not eligible for retrieval.
- `scripts/build_reviewed_corpus.py` builds a local retrieval index only from signed, current, rights-verified items. `scripts/search_reviewed_corpus.py` then performs lexical retrieval and returns source-linked passages without a model or network call. The index is currently empty, so it abstains.
- `tests/fixtures/hinglish-redteam-v2.jsonl` contains 100 synthetic Hinglish starter cases, including prompt injection attempts. `tests/fixtures/crisis-multilingual-301-v1.jsonl` combines those with 67 English, 67 Hindi and 67 Marathi cases. All language/clinical labels remain pending human review; CI validates fixture structure only, not detector or model behaviour.


### Final deployment and CI check · 24 November 2026

- Current main commit: `73c49f4182ef6befc37a8b760090acbccec1ebea`.
- Production deployment: `dpl_3joScLaijXWdRndiNcBw48itcvJc` · READY, with the stable `aaramora-platform.vercel.app` alias assigned.
- Latest GitHub content-check run [45391042468](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/45391042468): success; 97 website/content tests and 6 retrieval-only tests passed; catalogue validation passed for 49 records.
- The 301-case crisis fixture pack is synthetic and structurally checked only. It has not been run against a model or safety classifier.
- The public support register contains only 14416 and 112. Named human review remains pending.
- The Pune Access Map contains 25 official-page-listed service entries across 10 facilities. It is not a confirmation of live availability or quality.
- A fresh whole-site browser, screen-reader, 200% zoom, slow-network and Lighthouse audit is still required for this exact production deployment. Automated CI and Vercel READY status do not complete those human checks.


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


## Shared shell and long-page release work · 16 December 2026

The current Phase 2–4 release candidate is developed on branch feat/complete-phases-2-4-release. It standardises the support ribbon, navigation, Quick Exit, Tonight Mode and footer across public pages and utility routes; adds jump indexes and local guide discovery for long pages; and progressively renders the 49-entry Reading Library catalogue without changing source records or filters. Shared release components are in assets/css/sitewide-release.css. The service-worker cache is v24.

The repository stores one canonical 16:9 master and one canonical 9:16 social export. Byte-identical -v1.mp4 aliases were removed after their Git blob IDs and sizes were verified. This phase branch still requires exact-commit CI and browser QA before merge; it has not been deployed to production by this change.
