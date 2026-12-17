# First-Visit Design System v2

**Product name:** AARAMORA  
**Tagline:** A gentle place to begin again.  
**Audience:** Adults in India, including people arriving under stress, with limited time, low-end Android devices, constrained data, or a preference for English, Hindi, Marathi or Romanised Hindi.  
**Role:** Mental-health information and help navigation. Not therapy, diagnosis, crisis response or an AI companion.

## Design idea

**A little light along the way.** A quiet, editorial photography-led visual language using real, licensed photographs of nature, books and human connection. No mascot or drawn character. Photographs do not speak, assess visitors, collect information or signal progress.

## Visual tokens

| Token | Value | Use |
|---|---|---|
| Warm ivory | `#F6F3EB` | Main background (`--paper`) |
| Soft white | `#FFFEFA` | Cards and reading surfaces |
| Forest green | `#20483D` | Primary actions (`--forest`) |
| Deep ink | `#203C34` | Main text (`--ink`) |
| Muted green | `#53675D` | Supporting text (`--muted`) |
| Soft sage | `#DFE9DE` | Calm surfaces (`--sage`) |
| Pale blue | `#E2EBE9` | Secondary surfaces |
| Muted lilac | `#E7E1EA` | Occasional accent |
| Warm clay | `#EBD8CC` | Warm accent |
| Soft gold | `#DDBA76` | Small decorative highlight only (`--turmeric`) |
| Quiet border | `#D9E1D8` | Outlines and dividers (`--line`) |
| Focus blue | `#1E5E91` | Visible keyboard focus (`--focus`) |

Colours are visual design choices, not treatment or calming claims. Check actual component states for WCAG 2.2 AA contrast. Use 4.5:1 minimum for normal text, 3:1 for large text and relevant non-text UI elements.

## AARAMORA homepage visual direction

The homepage uses an editorial, botanical direction rather than a generic wellness dashboard:
- Warm paper background, deep forest-green text and primary actions, restrained sage, pale blue, muted lilac and clay.
- Large serif hero typography paired with a system-first sans-serif body stack.
- Spacious section rhythm, soft 24–32 px radii, thin green-grey borders and low-contrast shadows.
- Photography is used in three optional pathway cards: journaling, supportive conversation and a clinician visit. Each image has useful alt text, lazy loading and a visible creator/source credit. Stock images must never be presented as AARAMORA members, testimonials or actual staff.
- The hero brand film is the 16:9 AARAMORA master, 33.325 seconds, with native controls, `preload=none`, `playsinline`, a poster and no autoplay. A separate link opens the 9:16 social edit.
- On smaller screens the hero stacks; pathway cards collapse into one column. The video remains 16:9 with native controls.

The current Pexels photographs are externally served image files. They contain no tracking SDK, but visitor browsers make requests to the image host; a later privacy/performance pass may self-host optimized licensed copies. Retain source, creator and licence metadata if images are replaced.

## Simple-first homepage update

The homepage uses progressive disclosure so first-time visitors see fewer choices at once:
- Keep five common destinations visible: Explore, Mental wellbeing, Relationships, Women's health and Find support.
- Group Gentle activities, Guides, Check-ins & planners, Reading library and Our promises inside a clearly labelled “More” menu. All destinations remain available; this is a grouping change, not feature removal.
- Keep the support ribbon visible at the top.
- Use one short explanation and two clear actions in the hero. The lower-priority “See how AARAMORA works” link remains available.
- Show the 16:9 AARAMORA brand film in the hero with native controls. Do not autoplay. The 9:16 edit remains available as a separate link.
- Use direct headings and short descriptions on the three image-led pathways: Write it down, Talk to someone and Find professional help.
- On mobile, the navigation is a compact Menu control. The grouped destinations remain accessible inside the expanded menu.
- Preserve all page sections, tools, routes, support links, language choices and quick exit. A layout simplification must not delete functionality.

## Typography

- Body: system-first sans stack with explicit Devanagari fallback (`Noto Sans Devanagari`).
- Editorial headings: restrained Georgia / serif fallback.
- Body size: 16–18 px; line height around 1.6.
- Reading column: approximately 60–75 characters.
- Test 200% text zoom, Hindi/Marathi shaping, conjuncts and line wrapping.
- Do not rely on a remote font service for critical content.

## Layout and components

- Crisis/help strip is present on every page and has working `tel:` links.
- Sticky header with four predictable routes and a compact language selector.
- Mobile menu has explicit expanded/collapsed state.
- One primary CTA per major section; secondary support route always visible.
- 44×44 px practical touch targets where possible.
- No hover-only functions.
- No autoplay, flashing, parallax, ambient audio or mandatory animation.
- Honor `prefers-reduced-motion`.
- Every page has a skip link, meaningful landmarks, focus styles and descriptive labels.
- Keep a blank-page quick exit, but state clearly that it does not erase browser history, logs or shared-device activity.

## Character: Kiran (provisional)

- No mascot, character or vector illustration. Use the typographic brand mark and relevant real photography.
- Optional decorative guide. Ignore it without losing information.
- No chat, memory, notifications, personal questions, moods, streaks, badges or progress states.
- Do not portray a visitor as broken, trapped, frightened or waiting to be rescued.
- Name/symbolism to be reviewed by Hindi/Marathi speakers and lived-experience co-designers.
- The character is not the platform brand.

## Copy rules

Prefer:
- “You can choose what feels useful.”
- “You can skip this.”
- “Here are a few options.”
- “This information may help you decide what to do next.”
- “This page was reviewed by…”
- “The platform cannot provide emergency help. Here are verified services.”

Avoid:
- “We know exactly how you feel.”
- “You are safe here” as an absolute guarantee.
- “Tell us what happened.”
- “Your healing journey starts now.”
- “Fix your mind.”
- “Complete your recovery.”
- Clinical, trauma-relief or diagnosis promises.
- Fake testimonials and fabricated success stories.

## Privacy and safety defaults

- No account gate for core content or help information.
- No server-side personal mental-health data in v1.
- Diaries and tools must remain local-only after code and network review.
- Do not send real user messages, diary entries, quiz answers or crisis inputs to free inference services.
- No analytics SDKs, heatmaps, ad pixels or retargeting on sensitive routes.
- Crisis information must work if AI, databases, third-party APIs or scripts fail.
- All help services need a source, owner, last-verified date and next-review date.


## Women's Health corner

Add a distinct top-level navigation destination: **Women's health**. Use a warm muted-clay / sage secondary surface, but keep the same typography, focus visibility, readable line length and card system. The corner should not use stock imagery or stereotyped pink/feminine iconography.

Content entry points:
- PMOS (formerly PCOS), using both terms for search during the naming transition.
- Endometriosis.
- Heavy / painful periods, fibroids and adenomyosis.
- PMS / PMDD.
- Perimenopause / menopause.
- Thyroid conditions.
- Iron deficiency / anaemia.
- Postpartum depression, anxiety and urgent postpartum psychosis information.

Each topic follows a consistent pattern: what it is, signs to discuss, what may help, when to seek assessment, what is uncertain, named reviewer, sources and review date.

The design must never imply that clicking a card identifies a diagnosis. No fertility claims, hormone-balancing promises, supplement stacks, medication doses, weight-loss messaging or one-size-fits-all diet advice. Use “what may help” rather than “how to cure / fix / balance hormones”.

Include the PMOS and midlife cognition research spotlight with the observational-evidence caveat. The brain-health study cannot be presented as proof of causation, brain damage or future dementia.

## Shared navigation and discovery refinements · 24 November 2026

The shared six-link navigation keeps Relationship Corner and Reading Library directly accessible while retaining Get help now, Understand, Tools and Trust. Its mobile panel is keyboard-operable, exposes expanded state, closes on Escape and outside click, and marks the current destination. The homepage adds two non-destructive discovery cards for relationship learning and reading. Reading Library format chips display live counts across Book, Video, Audiobook, Audio, Article, Blog and Image; counts overlap because a source may have multiple types. Existing reading shelves and the 49-record catalogue remain intact. Menu behavior is centralized in `site.js`; pages with a menu must load that shared controller.


## Homepage implementation alignment · 10 December 2026

The homepage has been brought into line with the simple-first direction above:

- The hero now leads with the promise “You don't have to figure everything out today.”
- Two primary choices are shown: Explore the guides and Find human support. “See how AARAMORA works” remains a quieter text link.
- The 16:9 AARAMORA master film is user-initiated, uses native controls, has a poster image and uses `preload="none"`. It does not autoplay.
- The first pathway row keeps Understand, Try something small and Find a person. Gentle activities and Tonight mode remain available as quieter secondary routes.
- Relationship Corner, Reading Library, the human-support details, Quick exit and Trust Ledger remain on the homepage.
- Homepage-only styling is scoped under `.home-page`; other page templates keep their existing layout. Desktop, tablet, mobile and Tonight mode rules are included.
- No tracking, accounts, third-party media hosts, new frameworks or server-side features were added.


## Homepage relaxation and encouragement photography · 10 December 2026

- The original AI-generated WebP visuals in this section were retired on 17 December 2026 and replaced with real, credited Pexels photographs.
- Rest & relaxation uses Annushka Ahuja's notebook-writing photograph (Pexels photo ID 8055496).
- Encouragement uses Nele Holemans' woman-by-window photograph (Pexels photo ID 28806780).
- Both cards remain optional pathways below the three main destinations. They do not replace existing navigation, support information or tools.
- Visible photographer/source credits identify both images as stock photography, not actual AARAMORA users, clinicians, reviewers or service providers.
- The previous local generated WebP files were deleted and removed from the service-worker cache. The current PWA icon uses the first-party reading-room photograph.
- The relaxation card links to Gentle Activities. The encouragement card links to the existing source-linked Reading Library. Copy avoids promising emotional or clinical outcomes.
- Both cards support desktop, tablet, mobile and Tonight mode. Existing page styles remain unaffected.

## Homepage photo visibility adjustment · 10 December 2026

- The two optional relaxation and encouragement photo cards now appear directly below the “Where would you like to begin?” introduction and before the three primary pathway cards.
- On desktop they use compact horizontal image-and-copy cards in a two-column row. On tablet they use one row per card; on small mobile they stack image above copy.
- This ordering makes both photo paths visible in the main homepage exploration area without hiding or replacing Understand, Try something small, Find a person, urgent support or secondary navigation.
- The photo section remains optional and contains no promise of a clinical or emotional outcome.


## Breadcrumb navigation, Back to calm links and access-map.js improvements · 13 December 2026

### Breadcrumb navigation

All 17 non-index HTML pages now carry `<nav aria-label="Breadcrumb"><ol>` structure immediately after their `<main>` opening tag. The last `<li>` has `aria-current="page"`. The homepage (`index.html`) deliberately has no breadcrumb.

CSS is in `site.css` under the comment `Task 11 / 13`. It uses `--muted`, `--ink`, `--focus`, `--surface`, `--line` tokens. The `›` separator is a CSS pseudo-element (`:before` on `li+li`) so it stays out of the accessibility tree. Tonight-mode overrides use `#9DBDAE` (muted teal) for links and `#E8E2D6` for the current-page item. `prefers-reduced-motion` is respected on the `.back-calm` transition.

Pages with inline-style layouts (relationships, check-ins, reading-library, yoga-and-breath, wellbeing) use `.breadcrumb.wrap` to inherit horizontal containment.

### Back to calm

Five deep pages (yoga-and-breath, womens-health, research, community, gentle-activities) carry `<a class="back-calm">← Back to home</a>` after the breadcrumb. It links to `index.html`. It is a secondary convenience route — not an emergency link. It must not be positioned to resemble crisis support content.

### Access Map JS

- Count now reads `data.services.length` (derived) rather than the hardcoded literal `25`.
- Separator fixed: original had double-encoded UTF-8 middot (`┬╖`); new code uses `\u00b7`.
- Null-safety added to all field reads.
- All DOM text written via `textContent` — no HTML injection path exists.
- Dataset schema has no cost or language fields; no filters for those were added.

### Language selector

The existing `id="support-language"` selector on `get-help.html` remains the only language control. It presents English (reference), Hindi (draft) and Marathi (draft) with a visible draft disclosure. No site-wide switcher was added — none is appropriate without a complete reviewed translation.

### .gitignore

Created `.gitignore` at repository root. Protects `.env.local`, `.vercel/`, `design-system-original.patch`, `*.patch`, `node_modules/`, `.DS_Store`. Preserves `.env.example` with `!`.



## Calm-first visit refinements · 13 December 2026

The homepage now makes immediate human support visible above the sticky header, then presents the three primary choices before optional pause and discovery content.

- The homepage support ribbon repeats only the approved national routes already used on internal pages: Tele-MANAS 14416 and Emergency 112, with the existing source-check date. It does not imply that AARAMORA itself is an emergency service.
- The first-visit pathway order is now Understand, Try something small and Find a person. Optional rest/encouragement photography appears after those primary choices so it does not interrupt the first decision.
- The pathway note says that every option is optional and no account is needed. It does not promise that the site is a safe place or guarantee an emotional outcome.
- Day/Tonight selection is remembered as the single non-personal key `aaramora-theme` in the visitor's own browser. The value is limited to `day` or `tonight`; it is not uploaded. If browser storage is unavailable, the toggle still works for the current page.
- Tool entries, safety-plan text, appointment notes and relationship reflections remain unpersisted and are not sent to AARAMORA.
- The optional pause content is secondary and skippable. No countdown, score, streak, forced disclosure or autoplay is introduced.


## Editorial cleanup and guide scannability · 13 December 2026

- The Get Help page links directly to Tele-MANAS 14416 and Emergency 112. Tele-MANAS copy states free 24×7 availability and 20 Indian languages based on its official service page; named human review remains pending. The 112 source date remains 24 November 2026.
- The Understand page links to human support from its introduction. Its 10 main guides are native collapsed-by-default details accordions, each with a visible author, pending clinical-review status, linked supporting research and next source-check date.
- The nine Relationship Corner guide cards are native accordions with pending clinical and safeguarding review status. Its 40-term concept glossary was already implemented with native details elements and is preserved.
- Footer feedback does not open an empty mailto draft. Until a real monitored address is supplied, the footer states that a feedback contact is not configured.
- Public implementation notes have been removed from About, Reading Library, Yoga & Breath, Research and Women's Health. Rights and source-ingestion restrictions remain in internal docs and item-specific notices.
- Suicide/self-harm public wording is not published. The suggested paragraph is a review draft only in docs/CONTENT_GOVERNANCE.md, awaiting named clinician and safeguarding approval.
- No shared-template/build system was added: current production remains static multi-page HTML/CSS/JavaScript.


## Reading Library editorial publication system · 14 December 2026

The Reading Library uses a page-scoped publication system that extends, rather than replaces, the AARAMORA site identity. The local scope is `body.reading-library-page` because shared `site.css` is loaded after the page's inline styles.

### Locked Reading Library tokens

| Token | Value | Use |
|---|---|---|
| Paper | `#F6F3EB` | Reading Library page background |
| Ink | `#203C34` | Primary text and display headings |
| Forest | `#20483D` | Primary actions and selected formats |
| Sage | `#E8EEE6` | Filter surface and supporting panels |
| Parchment | `#F7F0E4` | Rights, source restrictions and disclosures |
| Quiet border | `#D9E1D8` | Rules and card boundaries |
| Warm surface | `#FFFEFA` | Catalogue, resource and book cards |
| Focus | `#1E5E91` | Keyboard focus |
| Secondary text | `#536157` | Descriptive copy |
| Muted metadata | `#64746A` | Eyebrows, captions and source metadata |

These values are re-declared on `body.reading-library-page` to prevent later-loaded shared root tokens from silently changing the Reading Library palette. Georgia is the editorial display face; the existing system sans stack with Indic fallbacks remains for body text and controls. No remote font is loaded.

### 12-column composition

- Main reading container: maximum 1200px, 28px desktop gutters.
- Hero: 7:5 desktop split; one column below 900px.
- Section heading: 12-column asymmetric layout; title spans seven columns, summary spans five, then both stack at tablet widths.
- Catalogue cards: span 4 columns on desktop, span 6 at tablet/narrow desktop, span all 12 on mobile.
- Curated resource and attachment-book cards: span 6 columns on desktop/tablet, span all 12 on mobile.
- Filter toolbar: prominent search spans eight columns and the remaining controls span four on desktop; search full-width and filters two-column on tablet; all fields full-width on mobile.
- Language coverage: two columns desktop/tablet and one column mobile.
- Start-here links are a numbered editorial index, while shelf navigation is a horizontally scrollable, keyboard-focusable row of 44px pills.

### Resource-card information hierarchy

Each dynamic source entry preserves its complete original data and presents the available fields in this order: editorial index; format and access/rights labels; title (native script where supplied); edition; contributors and source name; source description; languages, scripts, subjects, available formats and accessibility details; rights/jurisdiction/reuse; editorial review states; official access, rights-policy and provenance links; checked and next-review dates and verification method.

A field is shown only when the source record provides it, apart from explicit fallback language. Missing contributors, publishers, edition details or images are not fabricated. Long licensing and review information remains visible instead of being clipped to force equal-height cards.

### Day and Tonight

Day mode uses the token values above. Tonight mode keeps the shared site theme and applies page-specific overrides to the hero, metadata, filter panel, format chips, results, rights/review panels, curated cards, book shelves and footer. New hover and transition treatments respect `prefers-reduced-motion`. Forced-colour overrides retain visible boundaries and inherited system colours.

### Technical constraints

The implementation stays static HTML/CSS/JavaScript. Catalogue data continues to be loaded from `data/library.json`; content-type counts are computed from those records; filters compose without changing record content; general-library search re-applies after asynchronous catalogue insertion; and no visitor query or mental-health data is sent to a service. The service-worker cache version is advanced whenever the first-party Reading Library controller changes.


## Faith and Wisdom tradition index

The Reading Library exposes seven visual entry cards in a three-column desktop grid, two columns at tablet and one column on mobile. Each card links to its matching tradition anchor on the canonical Faith and Wisdom page. Artwork is constrained with `object-fit: contain` so title pages and manuscript folios retain their proportions. Captions distinguish a specific edition title page from a historical folio or contextual photograph; no generic or generated image is presented as a publisher cover. The index is navigation only and does not duplicate canonical catalogue records.


Jewish tradition preview currently uses the repository's JPS 1917 Tanakh title-page asset. Its source-file provenance and edition rights remain a manual release check; the interface does not claim a licence until that review is recorded.


## Reading Library: consolidated editorial grid

A dedicated page stylesheet, /assets/css/reading-library.css, is loaded after shared /site.css. Shared navigation, support, footer and Tonight Mode remain global.

Palette: warm paper #F6F3EB, deep ink #203C34, forest #20483D, sage #E8EEE6, parchment #F7F0E4, border #D9E1D8, surface #FFFEFA, muted text #536157, metadata #64746A, focus #1E5E91.

Grid: 1200px max width, 12-column internal layout. Hero 7:5 desktop. Catalogue 3 desktop / 2 tablet / 1 mobile. Curated resource and book shelves 2 desktop/tablet / 1 mobile. Faith & Wisdom index 3/2/1.

Catalogue details: front of each card keeps format, access and rights status, title, edition, contributors and source identity visible. Full language/script, subject, format, accessibility, item rights/reuse and editorial review remain in accessible details/summary disclosures.

Imagery: only source-matched local covers, title pages and manuscript folios are used. Captions identify source folios as folios, not jackets. No generated or invented edition covers. Copyrighted titles without cleared exact-edition artwork remain bibliography cards.

- Catalogue filter toolbar has three equal columns on desktop, two on tablet and one on mobile; search spans two columns on desktop and the full row on tablet/mobile.


## Bookshop-style Reading Library gallery

- Page stylesheet `/assets/css/reading-library.css` retains AARAMORA warm paper `#F6F3EB`, deep ink `#203C34`, forest `#20483D`, sage `#E8EEE6`, parchment `#F7F0E4`, quiet border `#D9E1D8` and muted text `#536157`.
- Hero now contains the global search control; below it, six image-backed browse cards link into the main shelves.
- Static cards (`.grid`, `.books`, `.catalog-grid`) use 3 columns desktop, 2 tablet and 1 mobile. Quick browse uses the same 3/2/1 rhythm. Dynamic result cards use a large image-first stage and preserve source, edition, access and rights detail.
- Image policy: authentic source title pages, covers and folios are identified as the specific source image; contextual category photography is labelled as photography and never as a publisher cover. No generated or synthetic image may be presented as a specific commercial edition.
- User journey: subject/shelf choice → search and relevant filters → image-led record → access method and licence/provenance. “Read”, “borrow” and “download” remain distinct from any purchase or redistribution permission.


## Research and agent tooling · 15 December 2026

- `docs/BOOK_WEBSITE_BENCHMARK.md` records 17 retailer/publisher/library/archive references, including India/Indic sources and the UX patterns adapted for AARAMORA.
- `docs/BOOK_CATALOGUE_TAXONOMY.md` and `data/reading-library-taxonomy.json` define a proposed tradition/subject/content-form/language/script/edition/access/rights model. It is a proposal, not an auto-classification of the existing 49 records.
- `docs/COVER_IMAGE_SOURCE_STRATEGY.md` defines exact-edition artwork matching and API/rights rules.
- The original warm-paper/ink/forest/sage/parchment/border tokens remain locked. Benchmark research must not import retailer brand identities or checkout affordances.
- Repo-local Codex skills live in `.agents/skills/`; Codex project agents live in `.codex/agents/`; Copilot profiles live separately in `.github/agents/`.


## UI/UX Pro Max design audit and metadata contrast · 15 December 2026

- The installed dataset supports the current direction: Editorial Grid / Magazine for publishing/long-form content plus Minimalism & Swiss Style for search/filter usability. AARAMORA uses the editorial structure with restrained, functional controls, not an off-the-shelf preset.
- No palette swatches were replaced. The small metadata token was adjusted from #64746A to the existing muted colour #536157 after contrast calculation found the former fell below 4.5:1 on paper/sage/parchment. This token-level use change keeps the chosen identity intact while meeting the small-text contrast target on the four light surfaces.
- Typography rows suggest Cormorant Garamond + Libre Baskerville, Newsreader + Roboto and Crimson Pro + Atkinson Hyperlegible as future test candidates only. Current Georgia/Times fallback remains until font licensing and visual tests are done.
- Design QA must continue to check text reflow, focus visibility under sticky UI, image lazy loading, reduced motion and filter-chip wrapping.


## Signal Editorial layer · 16 December 2026

The site-wide interface now adds a second visual register to the existing Sandhya paper / forest / sage / turmeric identity. The reference direction is drawn from the supplied mobile examples: deep blue feature surfaces, emerald and cyan accents, numbered editorial cards, concise hierarchy, compact information panels and vertical mobile layouts. It does not reproduce Instagram controls or imply a social feed.

### Added tokens

| Token | Value | Use |
|---|---|---|
| Signal ink | `#0B1B24` | Dark feature panels |
| Signal navy | `#0D2B3E` | Reusable feature surfaces |
| Signal blue | `#16445B` | Secondary depth and media surfaces |
| Signal emerald | `#39C98D` | Positive / interactive accent |
| Signal mint | `#81E5B6` | High-contrast dark-panel accent |
| Signal cyan | `#59C8E9` | Secondary highlight and link accent |
| Signal line | `rgba(71,154,155,.24)` | Dark-panel borders |

These are interface colors only. Green/yellow/red relationship flags are semantic labels in that specific educational guide; they are not a site-wide emotional or clinical status system.

### Shared components and page scope

- The shared `site.css` layer updates card elevation, buttons, active navigation, page-title accent bars and standard heroes across pages that load the stylesheet.
- Standard non-home, non-Relationship heroes use a deep navy / forest surface with restrained emerald and cyan glows. The homepage hero keeps its page-scoped Sandhya editorial composition. The Relationship Corner keeps its page-specific photographic editorial hero and flag feature section.
- Reusable classes: `.signal-panel`, `.signal-grid`, `.signal-card`, `.signal-rank`, `.signal-chip`, `.signal-track`, and `.signal-image-frame`.
- Shared components remain mobile-first. Feature grids collapse at tablet/mobile breakpoints; cards use small hover elevation only on hover-capable devices.
- Focus indicators remain visible. Reduced-motion preferences disable hover movement and transitions.
- No automatic playback, flashing, parallax, ambient audio, forced progress state, user streak, points, likes, or social ranking has been added.

### Relationship Corner flags

The Relationship Corner uses the green/yellow/red spectrum for educational recognition:
- Green: respect, autonomy, privacy, equal voice, reliable actions, repair and ongoing consent.
- Yellow: behaviour that needs attention, particularly when repeated or dismissed.
- Red: fear, threats, sexual coercion, physical harm, surveillance, isolation, control or stalking.

The spectrum is not a diagnosis, abuse-risk instrument, compatibility score or instruction to stay/leave. A severe event does not need repetition before a person seeks support. The guide points to private support rather than confrontation when red flags appear.

All core site pages and 404/offline utilities load `site.css`; the shared layer is therefore available throughout AARAMORA without duplicating CSS in each HTML page.


## Sitewide visual system and image coverage · 16 December 2026

The root `design.md` is the authoritative design-agent contract. It defines the Sandhya Editorial base identity, restrained Signal Editorial feature register, production palette, type hierarchy, spacing, photo sourcing and provenance rules, responsive breakpoints, accessibility and release gate.

- Shared `.site-visual` panels now provide a responsive text-plus-image anchor on help, directory, check-in, community concept, gentle activity, offline, privacy, relationship glossary/reflections, research, tools, trust, wellbeing, women's health and yoga pages.
- About now uses the existing brand-film still-life image as an explicit visual introduction. Home, Reading Library, Faith and Wisdom, and Relationship Corner keep their page-specific film, photo and authentic catalogue image systems.
- The nine earlier AARAMORA SVG illustrations have been retired. Their replacement visuals are real, credited photographs; none is presented as a person, facility, map, treatment outcome or endorsement.
- `scripts/check-public-site.js` now requires a meaningful image or video poster on every public route, checks local image/poster assets, and continues to enforce alt text and intrinsic dimensions.
- Service-worker cache is `aaramora-support-v19`, precaching the added visual assets.
- `tests/check_homepage_redesign.py` adds route-wide visual coverage and cache assertions.
- The Figma file `AARAMORA — Visual Design System` contains editable token foundations and the route visual system specimen; the repository remains the implementation source of truth.


## Editable Figma foundations

Figma source: [AARAMORA — Visual Design System](https://www.figma.com/design/3J9MXZSUUZ5cRYAvanGaJE/AARAMORA-Visual-Design-System?node-id=5-75)

Page `00 Foundations` contains 22 colour variables, 10 layout variables, four editable text styles, a complete palette specimen, typography specimens, a responsive Signal feature-panel example and the page QA rules. The connected Figma file uses Cormorant Garamond as an available visual serif specimen; production CSS remains Georgia/system serif. The repo's `design.md` and CSS remain the implementation source of truth.


## Sitewide implementation status

Root `design.md` is the visual source of truth for every public route and utility page. `site.css` implements the shared tokens, type scale, page width/gutters, responsive rhythm, common control sizing, Tonight mode and reduced-motion rules. The Reading Library (`assets/css/reading-library.css`) and Relationship Corner (`assets/css/relationship-visual-refresh.css`) retain their page-specific editorial composition but now inherit the canonical Sandhya base tokens. Signal is an opt-in feature register, not the default surface for every page. The internal `research/visual-report.html` also loads `/site.css` and is explicitly `noindex,nofollow`.


## Phase 1 responsive contrast corrections · 16 December 2026

- Reading Library Signal hero now uses explicit on-dark foreground tokens: `#F6F0E1` for primary text and `#D7D0BE` for supporting copy, including the kicker, lead, metadata and photo caption.
- The emphasized H1 phrase uses a light warm clay `#F0B39A`, preserving the editorial rust accent while maintaining legibility on the navy hero.
- The review-status note remains a light parchment panel with dark ink text in both Day and Tonight modes; it is not left to inherit low-contrast hero or theme text.
- About attribution content is allowed to wrap at narrow widths. Trust's existing labelled, keyboard-focusable `.table-scroll` remains a contained horizontal scroller rather than forcing page-level overflow.
- Contrast and overflow rules are page-scoped or component-scoped; no global palette or catalogue content was changed.


## Shared navigation and long-page components · 16 December 2026

- The support ribbon, six-link primary navigation, current-route state, Quick Exit, Tonight Mode and footer use the same page shell across all public pages, including offline and 404.
- The support-source check dates are driven by data/service-links.json; they do not imply clinical review.
- assets/css/sitewide-release.css contains reusable .theme-toggle, .page-index, .topic-search, .page-disclosure and topic shortcut styling. The foundation site.css is kept focused on shared design tokens and pre-existing components.
- Page indexes are contextual and non-sticky on narrow viewports. The Relationships page retains its safety-first entry order. Wellbeing guide disclosures stay native HTML; local search only hides non-matching guides while a query is present.
- The Reading Library catalogue progressively reveals matching cards in groups of 12 while preserving all source records and the combined filter model.
- Day and Tonight styles, focus indicators, reduced motion and forced-colour styles remain part of the review requirements.


## Reading Library photographic artwork integrity · 17 December 2026

- The former first-party cover SVGs have been removed. Named publications use source-matched covers or historical scans; generic entries use real contextual photography and never pretend a generic photo is a publisher cover.
- Existing cover borders and rules use the Reading Library palette (`#C6D3C5`); keep them visible on both light and dark cover backgrounds.
- Long cover titles and contributor credits must occupy separate baselines with adequate spacing. The Seven Principles cover now uses three title lines followed by a distinct author line.
- The existing AARAMORA-authored artwork remains labelled as original art, not a publisher-issued cover. No new or externally sourced imagery was added.


## Understand guide photography and page-art refinement · 17 December 2026

- Get Help, Tools, Trust and Understand use real contextual photography. Captions and nearby text make clear that stock photographs do not depict AARAMORA facilities, user records, accreditation or treatment outcomes.
- The ten native Understand accordions use real photographic context rather than a vector sprite. Keep the visible summary text as the accessible name; the photographs are decorative and must not imply diagnosis or clinical status.
- The sprite is local and included in service-worker cache `aaramora-support-v28`. Preserve the existing native `<details>` behavior, Tonight-mode treatment, responsive reflow and visible keyboard focus.
- Open Meadows and Selfmora were checked as visual references; none of their licensed artwork was reused.


## Homepage pathway photography refresh · 17 December 2026

- The three primary homepage pathways use credited Pexels photographs for Understand, Try something small and Find a person.
- Keep each image decorative inside its existing labelled link; preserve the current 3-column desktop and stacked mobile reflow, hover/focus states, and Tonight palette.
- The former vector artwork has been removed from the service worker. Optional pause cards now use credited, real Pexels photographs.


## Sitewide photography and card-grid release · 17 December 2026

Selected editorial hero visuals across Check-ins, Relationship Reflections, Relationship Glossary, Yoga & Breath, Gentle Activities, Pune Access Map, Women's Health (draft), Research (draft) and Community (future concept) now use credited Pexels photography. The image is contextual and never substitutes for support details, directions, evidence or clinical review. Captions identify the photographer and make clear when the scene is stock imagery. All decorative SVG assets have been retired. Use real photographs for editorial context and exact source-matched scans for named publications; use native text and CSS for controls.

Selected content-card grids share consistent gutters, equal-height rows, restrained borders and shadows, image crop ratios, and responsive 3/2/1-column breakpoints. Site-specific grids such as the Reading Library cover catalogue and the Relationships visual system keep their dedicated rules. Day and Tonight themes, keyboard focus, hover-only avoidance and reduced-motion support are included in the shared CSS. Pexels images use responsive width candidates and remain remote CDN requests; the Trust/Privacy disclosures and image-credit register document that dependency. This release does not claim a formal WCAG audit or user study.


## Final sitewide photography and grid pass · 17 December 2026

The visual system now uses credited photography for selected page-level visual anchors across the public website: Get Help, Understand, Tools, Trust, Check-ins, Relationship Reflections, Relationship Glossary, Yoga & Breath, Gentle Activities, Pune Access Map, Privacy, Women's Health (draft), Research (draft) and Community (future concept), as well as the homepage pathway and discovery cards. Photo sources, creator links and usage notes are recorded in docs/IMAGE_CREDITS.md.

Photographs are illustrative stock scenes. They are not AARAMORA visitors, clinicians, providers, partner organisations, testimonials, actual service locations, clinical outcomes or endorsements. The page-specific caption and alt text must accurately describe the scene and maintain that distinction. Service/route pages do not use the photograph as a substitute for verified contact information or service details. Women's Health, Research and Community remain clearly identified as draft/future concepts.

Selected content/service grids now share a 3-column desktop, 2-column intermediate and 1-column narrow layout, with aligned heights, consistent gutters, 16:9 image windows, quiet borders and controlled shadows. Bespoke systems (especially Reading Library source covers and Relationship Corner content) retain their own layouts. The common visual component remains compatible with Day and Tonight themes, keyboard focus and reduced-motion preferences.

Pexels photos are delivered remotely with responsive width candidates (640, 960 and 1440 pixels). They are not local WebP assets. The browser requests images from the Pexels CDN; this is disclosed in Trust/Privacy and the service-worker offline core does not attempt to cache third-party photo URLs. The cache namespace is `aaramora-support-v33`.

This is a visual implementation record, not a formal WCAG 2.2 AA audit, clinical sign-off, safeguarding approval or representative user study. Run the automated content/site checks and the documented manual keyboard, screen-reader, zoom, reduced-motion, Day/Tonight, low-bandwidth and real-device reviews before treating those independent gates as satisfied.


## Peaceful sage palette · 17 December 2026

The shared interface palette has been shifted to a softer, lower-saturation sage/eucalyptus family:

| Role | Day | Tonight |
|---|---|---|
| Page background | `#F4F7F2` | `#1D2A25` |
| Card surface | `#FCFDF9` | `#293932` |
| Primary text | `#263C34` | `#EAF1EA` |
| Supporting text | `#5D7166` | `#C4D2C8` |
| Primary action | `#426754` | `#567B67` |
| Navigation | `#355C4B` | `#E5EEE6` |
| Soft surface | `#E6EEE7` | `#34483D` |
| Border | `#D9E3DB` | `#495D51` |
| Focus | `#1E6470` | `#93CED0` |
| Small accent | `#B99A58` | `#D0B77F` |

Normal text and button pairs were selected to retain strong contrast against their intended backgrounds. Warm rose warning surfaces and pale amber review/draft notices remain distinct so safety information is not lost inside the neutral palette. The Reading Library retains its deep eucalyptus literary hero, while its shelves use the shared sage surfaces. This is a colour-only refinement; typography, spacing, layout, navigation destinations, images, copy and functionality are unchanged.


## Peaceful sage colour pass · 17 December 2026

A colour-only update was applied across the shared stylesheet and page themes. The interface now uses a cool, soft sage-white page background (`#F4F7F2`), near-white surfaces (`#FCFDF9`), deep pine text (`#263C34`), eucalyptus primary actions (`#426754`), sage navigation accents (`#355C4B`), mist borders (`#D9E3DB`) and restrained brushed gold (`#B99A58`). The support ribbon and navigation use pale sage surfaces. The browser theme colour and favicon match the revised palette.

Tonight Mode uses a low-glare eucalyptus-charcoal background (`#1D2A25`), layered deep green surfaces, soft sage controls and pale teal focus rings. The Reading Library retains its darker literary hero but its surrounding shelves use the shared sage palette. Relationship Corner role tokens were updated to match. Emergency and urgent warnings retain distinct warm rose tones; draft/review notices retain a pale amber treatment.

Palette implementation lives at the end of `assets/css/sitewide-release.css`, after page styles, so it applies consistently without changing page layout, typography, photography, navigation labels or interactions. Service-worker cache v34 invalidates the previously cached release styles. The white-on-eucalyptus primary action and muted body-text pairs were checked for sufficient text contrast; run the site's standard automated checks before deployment.

## Quiet Garden visual system v1 · 17 December 2026

The shared visual language is refined as **Quiet Garden**: warm, low-glare paper surfaces; soft eucalyptus and moss greens; deep pine text; a restrained brushed-gold detail; and a small clay accent reserved for non-urgent editorial moments. This is a visual identity choice, not a clinical or therapeutic claim.

### Shared colour tokens

| Role | Day | Tonight | Use |
|---|---|---|---|
| Page background | `#F7F5EF` | `#1D2A24` | Main canvas |
| Card / reading surface | `#FFFEFA` | `#293A31` | Cards and reading surfaces |
| Main text | `#26372F` | `#F2F0E6` | Headings and body |
| Supporting text | `#52665A` | `#D0D9CE` | Supporting copy |
| Primary action | `#365C49` | `#6E9879` | Primary buttons |
| Primary action text | `#FFFFFF` | `#14241B` | Text on primary action |
| Sage surface | `#E9F0E8` | `#24352B` | Calm section bands |
| Border | `#DCE4DA` | `#4B6052` | Dividers and card edges |
| Focus | `#1E6470` | `#A8D9D5` | Keyboard focus |
| Warm accent | `#B58A55` | `#D8BD83` | Small decorative details |

### Application rules

- The support ribbon remains visible and distinct, but uses a gentle sage surface rather than a high-contrast promotional strip.
- The sticky navbar uses a warm near-white surface, deep-green links, a quiet active-page marker and a restrained warm top rule. Remove the old multi-colour gradient stripe.
- The homepage hero moves from warm paper to a subtle pale-sage tint. The headline remains the strongest visual element; actions use one clear primary green and one quiet outlined secondary.
- Cards use near-white reading surfaces, thin sage-grey borders and very low shadows. Use background changes to group sections rather than adding more borders or gradients.
- The trust section is a pale sage panel in Day Mode, with an unmistakably readable CTA. Tonight Mode uses a forest surface with the same hierarchy.
- Keep emergency and warning states semantically distinct. Do not recolour urgent warnings as decorative clay cards.
- Preserve the serif editorial headings, system-first body typography, existing content, image choices, routes, support links and information hierarchy.
- Apply the same token roles across every page while retaining intentional page-specific semantic accents, including Relationship Corner and Women's Health.

### Accessibility and verification

The following chosen text/background pairs are tested in the homepage regression suite and meet WCAG AA's 4.5:1 normal-text minimum: pine on paper, muted green on paper, white on primary green, pine on sage, warm-white on night forest, night supporting text on night forest, and dark text on the night primary action. Continue to check every page-specific component state, focus indicator, form control and urgent message; palette tokens alone do not establish whole-site conformance.

Respect `prefers-reduced-motion`. Motion is never required to understand hierarchy or action. Do not add autoplay, pulsing, parallax or ambient audio.

### Cache release note · 17 December 2026

The Quiet Garden CSS is included in the service-worker core precache. Its release increments the cache name to `aaramora-support-v35` so existing installations replace their cached shared stylesheet on activation.


## Production trust-panel contrast guard · 17 December 2026

The homepage trust panel now has a final high-specificity contrast guard after all shared and page-level rules. Day Mode uses warm paper `#F7F5EF`, sage `#E9F0E8`, deep pine text `#26372F`, and a deep-green CTA with an explicit white label. Tonight Mode retains warm forest surfaces with pale text and a distinct eucalyptus action. Trust-point chips have explicit foreground and surface colours in both themes. On narrow screens the panel becomes a single-column layout with wrapping chips and a visible, content-sized CTA.

The service-worker cache advances to `aaramora-support-v36` so visitors replace cached CSS. Automated checks must pass, then verify the production page in Day and Tonight Mode at desktop and mobile widths before release is considered complete.


## Stillwater Night theme refinement · 17 December 2026

The night theme is a warm, low-glare forest-charcoal interpretation of Quiet Garden, not a pure-black inversion. It uses layered pine-charcoal surfaces (`#171F1C`, `#202B25`, `#29372F`), warm ivory primary text (`#F1EEE4`), muted eucalyptus secondary text (`#C5D0C4`), desaturated botanical action green (`#A8C6AD`), and restrained warm brass (`#D7BE8A`). The navbar is near-opaque and calm; active navigation has both a surface change and an underline cue. The homepage hero, pathways, support cards, discovery cards, controls, trust hand-off and footer use the same role-based palette. Urgent states retain a distinct muted clay-red treatment.

Contrast spot-checks: primary text on base 14.48:1; secondary text on base 10.56:1; secondary text on raised surface 9.20:1; primary action text on botanical action surface 8.61:1; warm brass on raised surface 8.11:1. These are palette checks, not whole-site WCAG conformance. Continue testing individual components, focus states, form controls and page-specific modules.

Research rationale follows W3C guidance that dark themes are not limited to black-and-white and that author-defined foreground/background pairs are needed for predictable contrast; Material dark-theme guidance on restrained, desaturated accent colours and differentiated surfaces; and WCAG AA contrast thresholds. Night Mode is a visual preference, not a treatment for sleep or eye conditions.

Research:
- W3C CSS Color Adjustment Module: https://www.w3.org/TR/css-color-adjust-1/
- Google Material dark theme design lab: https://codelabs.developers.google.com/codelabs/design-material-darktheme/
- Chrome accessible colour guidance: https://developer.chrome.com/docs/modern-web-guidance/guides/visual-design/color
- MDN contrast guidance: https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides/Understanding_WCAG/Perceivable/Color_contrast


## Daybreak Garden theme refinement · 17 December 2026

Day Mode now uses a warm parchment canvas (`#F7F5EE`), soft white cards (`#FFFEFA`), pale eucalyptus section surfaces (`#EEF2EA`), deep readable pine ink (`#263B31`), muted pine-grey supporting text (`#56675C`), forest actions (`#315B46`), and restrained brass/clay semantic accents. Navigation has a warm translucent surface, clear active-page state and calm hover treatment. The homepage hero uses low-contrast botanical warmth rather than a saturated gradient; the trust hand-off becomes a pale sage/clay wash rather than a dark banner. Shared cards, controls, footer, notices and page indexes follow the same roles. Urgent notices remain distinct.

Principal colour-pair checks: #263B31 on #F7F5EE = 10.8:1; #56675C on #F7F5EE = 5.7:1; #FFFFFF on #315B46 = 7.1:1; #294A37 on #E8EEE5 = 7.5:1; #80632F on #FFFEFA = 5.7:1. These calculations are palette checks, not a whole-site WCAG audit. Test individual page modules, link states, controls, image overlays and text on tinted surfaces in a browser.

Research:
- W3C WCAG 2.2 contrast minimum: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- W3C Design System contrast notes: https://design-system.w3.org/settings/
- MDN WCAG colour contrast guidance: https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides/Understanding_WCAG/Perceivable/Color_contrast
- GOV.UK WCAG 2.2 practical guidance: https://www.gov.uk/service-manual/helping-people-to-use-your-service/understanding-wcag


## Stillwater Night final polish · 17 December 2026

A final refinement pass reduces visual noise and improves hierarchy: warm charcoal-green canvas with very subtle botanical ambient light, more consistent raised card surfaces, clearer ivory headings and eucalyptus copy, restrained brass eyebrow accents, calmer navigation spacing, and consistent mobile tap targets. Primary actions use a desaturated botanical green with dark text. Cards have subtle lift only on hover; reduced-motion users do not receive the lift. This is a visual refinement, not a therapeutic intervention or sleep aid. Preserve the WCAG contrast checks above and review all real rendered components.


## Whole-site finish pass · 17 December 2026

Final shared CSS pass improves reading measure and line-height, heading rhythm, card shape consistency, media overflow safety, table and blockquote surfaces, anchor/keyboard scroll offsets, 44px primary control minimums, explicit focus indicators in both themes and reduced-motion behavior. Applied separately to Daybreak Garden and Stillwater Night without changing theme selection logic. This is a shared presentation layer, not a content or clinical review. Verify on representative short/long pages, mobile widths, forms, tables, accordions, high zoom, keyboard and screen reader.

Research baseline: WCAG 2.2 requires normal text contrast at least 4.5:1, large text 3:1, minimum target size 24x24 CSS px subject to exceptions, and visible keyboard focus. See https://www.w3.org/TR/WCAG22/ and https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html. Microsoft mental-health cognition guidance advises restrained, balanced colour, lower visual intensity and user choice: https://inclusive.microsoft.design/tools-and-activities/MentalHealthCards.pdf.


## Stillwater Night contrast correction · 17 December 2026
Production screen-recording review found a section heading rendered too dark against a dark green section surface. The final Tonight Mode cascade explicitly assigns warm ivory to heading roles, soft eucalyptus to reading copy, and clearer tonal steps to section and card surfaces. Links, form placeholders, focus indicators and semantic notices receive explicit night-theme colours. The palette remains low-chroma and forest-based, without pure-black inversion. Daybreak Garden is unchanged.

Updated roles: canvas `#18221D`, card `#222F28`, raised card `#2B3A31`, primary text `#F4F1E8`, supporting text `#D8E0D5`, muted text `#C1CEC2`, border `#596D5E`, botanical action `#B7D0B9`, brass `#D9C394`. Verify computed foreground/background pairs on actual page components.


## Real-image policy and Library category cards · 17 December 2026
Use authentic publication covers for named books, source scans for historic texts, and real contextual photography for place/collection categories. Do not create fabricated book covers or use custom SVG artwork as publication imagery. The six Library discovery cards and the remaining catalogue shelves use source-matched publication images or real contextual photography. Open Library cover endpoints link to their edition records; the State Library of Victoria reading-room photograph is credited to Nathaniel Watson under CC BY 3.0. External image failures fall back to the local reading-room still-life photograph. The sitewide photo-only audit is complete.


The second Library pass replaces SVG artwork for named relationship titles with actual edition cover images from Open Library. Edition identifiers were checked against catalogue records before wiring the cover URLs. Open Library's cover guidance recommends direct Covers API image sources for public display; source credit and a catalogue link should remain available. Generic portal entries use contextual photographs, clearly labelled as such. The portal imagery no longer uses vector artwork or fabricated publication covers.


The 404 route now uses a real credited support-context photograph instead of the previous SVG safe-corner illustration. Inline brand marks use the typographic glyph; interactive controls remain native HTML/CSS. All Library portal art has been replaced with source-matched images or real contextual photography.


## Real photography policy · 17 December 2026

Use real photographs for visual storytelling throughout the production site. Use verified publisher covers or source scans only when they match the exact named publication or edition. If no exact cover is available, use contextual editorial photography with an explicit note that it is not the publication cover. Never create a fabricated jacket or substitute vector artwork.

Functional interface icons and the browser favicon are separate from content imagery. Keep interface affordances accessible and restrained; do not use decorative vector artwork as a substitute for photography. The Library's dynamic catalogue fallback and Understand accordion cues use credited Pexels photographs; concept-report visuals use source-linked real photography. The service-worker cache is versioned with the asset change.


## Site-wide SVG retirement · 17 December 2026

The production asset policy is now photographic: real WebP photos for editorial imagery, exact edition covers or source scans for named publications, and no custom SVG image assets or inline SVG illustrations. The brand mark uses a text glyph. The Check-ins and Yoga & Breath hero visuals use credited Pexels photographs. The PWA icon uses the real first-party reading-room photograph. Native controls and CSS affordances remain functional and accessible; they are not replaced with decorative photos.

The source tree contains zero SVG files. Production HTML, CSS, JavaScript, the web manifest, static build and service-worker precache must contain no SVG image references. The regression suite and build script enforce this rule. The PWA cache was advanced to v48. Remote stock photographs remain subject to their source licence and visible attribution; they are not presented as actual AARAMORA users, staff, clinicians or partner facilities.


## Real-photo-only production standard · 17 December 2026

This standard supersedes all earlier vector and illustration guidance in this document. All production imagery must be a real, licensed photograph or an authentic source-matched publication cover, title page or historical scan. AI-generated/synthetic images, custom vector illustrations, SVGs, sprites, inline SVG, SVG data URIs and vector favicons are not permitted.

The homepage optional-pause cards now use two credited Pexels photographs:
- Annushka Ahuja, [woman writing in a notebook](https://www.pexels.com/photo/a-woman-writing-on-the-notebook-8055496/), used for Rest & relaxation.
- Nele Holemans, [woman by a window](https://www.pexels.com/photo/casual-portrait-of-smiling-woman-by-window-28806780/), used for Encouragement.

The former AI-generated local homepage photographs and unused home WebP assets were removed. The PWA icon now uses `assets/reading-library-book-still-life.webp`, a real first-party reading-room photograph. Keep Pexels photographer links visible and retain their source URLs in `docs/IMAGE_CREDITS.md`. Stock images are illustrative only and must never imply that the pictured people are AARAMORA users, staff, clinicians or partners.


## Original AARAMORA palette restored · 17 December 2026

The original warm ivory and forest-green palette is the production Day Mode source of truth again: warm ivory `#F6F3EB`, soft white `#FFFEFA`, forest green `#20483D`, deep ink `#203C34`, muted green `#53675D`, soft sage `#DFE9DE`, pale blue `#E2EBE9`, muted lilac `#E7E1EA`, warm clay `#EBD8CC`, and soft gold `#DDBA76`. Layout, copy, photography, routes and product behaviour are unchanged. Semantic urgent/safety states retain their distinct warning colours. Tonight Mode remains dark with readable light text and uses the restored green/gold accent family. The service-worker cache is advanced to v49 so existing visitors receive the updated shared stylesheet. Recheck contrast for all component states and both themes; palette token checks do not establish whole-site WCAG conformance.

## Day and Tonight colour refinement · 17 December 2026

The palette uses shared semantic roles rather than assigning unrelated colours to components. Day Mode uses warm ivory `#F6F3EB`, soft white `#FFFEFA`, deep forest ink `#203C34`, forest actions `#20483D`, and quiet sage/blue/lilac/clay surfaces. Tonight Mode uses a deep green-charcoal canvas `#172820`, layered surfaces `#20372D` and `#294337`, warm off-white text `#F1F0E8`, muted text `#C3D0C4`, and soft sage actions `#B8D0B5` with dark text. Gold `#E3C18A` is reserved for small accents and focus, never long body copy. Warning, crisis and urgent states retain distinct semantic treatment in both modes.

Design intent: quiet, warm, grounded, reassuring and gently encouraging. Use one primary action per section; keep large reading surfaces low-noise; reserve lilac and clay for occasional supportive callouts; use borders and tonal separation rather than heavy shadows. Avoid bright white on pure black, neon greens, saturated large surfaces and low-contrast muted text. Day and Tonight are separate tonal systems, not simple colour inversions.

Accessibility checks are pair- and state-specific. Target at least 4.5:1 for normal text, 3:1 for meaningful component boundaries and graphical controls, visible keyboard focus in both modes, and never use colour alone to indicate meaning. These tokens do not constitute a complete WCAG conformance claim; run automated and manual checks across every route, interactive state and theme.

## Navigation and category colour identity · 17 December 2026

The six primary navigation destinations have distinct but related colour identities, carried into Tonight Mode with lower-luminance equivalents: Get help uses warm clay, Understand uses sage, Tools uses pale blue, Relationships uses muted lilac, Library uses soft parchment/gold, and Trust uses eucalyptus-grey. The homepage discovery cards and support choices echo their destination category. These are orientation cues, not status indicators; text labels, current-page semantics and focus states remain essential. Keep saturation restrained, preserve readable contrast, and do not colour every nested card independently. On small screens the same category colours remain visible in a stacked navigation list.

