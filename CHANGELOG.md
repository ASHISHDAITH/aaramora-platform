# AARAMORA — Visual Refresh Changelog

This file records every visual and UX change made in the design-system foundation batch. It is maintained alongside the spec in `.kiro/specs/aaramora-visual-refresh/`.

---

## Foundation batch — design system, fonts, tonight persistence, help pill, quick exit

### New files
- **`tokens.css`** — Single CSS custom-property file for colour, typography, spacing, shape, shadow and motion. Imported before `site.css` on every page. Defines day-mode tokens in `:root` and tonight-mode overrides on `body[data-theme="tonight"]`. Also zeroes all durations under `prefers-reduced-motion: reduce`.
- **`.kiro/steering/design-principles.md`** — Workspace steering document codifying non-negotiables, design system, art direction and UX principles. Active as a Kiro workspace rule.
- **`.kiro/specs/aaramora-visual-refresh/requirements.md`** — 15 implementation requirements (REQ-01 through REQ-15).
- **`.kiro/specs/aaramora-visual-refresh/design.md`** — Token map, typography scale, component anatomy, motion spec, responsive breakpoints, tonight-mode colour map.
- **`.kiro/specs/aaramora-visual-refresh/tasks.md`** — 15 implementation tasks with completion status.

### All HTML pages (16 files)
Every page `<head>` now includes:
1. **Inline theme-restore script** (2 lines, before any stylesheet) — reads `localStorage('aaramora-theme')` and sets `document.documentElement.data-theme` before first paint, preventing a flash of wrong theme.
2. **Google Fonts preconnect** to `fonts.googleapis.com` and `fonts.gstatic.com`.
3. **Google Fonts stylesheet** — Fraunces (variable opsz, wght 400/500/700, italic 400) + Inter (wght 400/600/700/800), `display=swap`.
4. **`<link rel="stylesheet" href="/tokens.css">`** — before `site.css`.

### `site.css`
- **Font references updated** — `:root` and `body` font-family now use `var(--font-sans)`. All heading rules (`h1`, `.page-title`, `.section-title`, `.support-card h3`, `.content-panel h2/h3`, `.pathway h3`, `.discovery-card h3`, `.guide h3`, etc.) use `var(--font-serif, Georgia, serif)` instead of bare `Georgia,serif`.
- **`.help-pill`** — New fixed/inline "Get help" pill. Mobile: `position:fixed; bottom:76px; right:20px`. Desktop (≥820px): static inline in header. Terracotta background (`var(--terracotta, #D98F6B)`), white text, min 44px, `border-radius: var(--radius-pill)`. Hidden on `.page-get-help` body. Tonight-mode override included.
- **`.qe-tooltip`** — Tooltip style for the Quick Exit one-time focus message. `position:absolute`, dark background, fade-in animation.
- **`@keyframes qe-fade-in`** — Fade + rise animation for the QE tooltip.
- **`.header-inner { position: relative }`** — Positioning context for the tooltip.

### `site.js`
- **Tonight mode localStorage persistence** — Toggle now saves choice to `localStorage('aaramora-theme')` and restores label on page load. Sets theme on both `document.documentElement` and `document.body` for compatibility with both the inline head script and the existing `body[data-theme]` CSS selectors.
- **Quick exit upgrade** — Click handler now calls `location.replace('https://www.bbc.co.uk/weather/1275339')` instead of relying on `href="about:blank"`. Esc×2 within 2 seconds triggers the same replacement (only when no nav panel or modal is open). One-time tooltip on first focus per session (`sessionStorage` key `aaramora-qe-seen`).

### Help pill added to all pages
`<a class="help-pill" href="get-help.html" aria-label="Get help now">🤝 Get help</a>` added before the tonight toggle on every page. `page-get-help` class added to `<body>` on `get-help.html` so the pill hides on that page.

---

## What was deliberately NOT changed

The following content was **restyled only** (no wording, number, link or date changed):
- Tele-MANAS number (14416), source links, "last verified" / "source checked" dates
- Emergency number (112), source links
- Postpartum psychosis guidance text on index.html, get-help.html and offline.html
- Footer disclaimer: "AARAMORA is an information and help-navigation prototype, not therapy, diagnosis or emergency response" and the Hindi/Marathi pending-review sentence
- All `.verify` text and official-source citations
- Women's health and research draft banners
- Trust Ledger content

---

## Tasks remaining (see `.kiro/specs/aaramora-visual-refresh/tasks.md`)

Tasks 3, 6–12, 14, 15 are not yet implemented. These cover: 4-item nav with "More" panel, homepage hero redesign, wavy section dividers, card polish and trust badges, footer redesign, language switcher, breadcrumbs, access-map filters, tonight-mode full CSS pass, and accessibility/responsive QA.


## 11 December 2026 · Homepage wavy section dividers

- Added two decorative inline SVG waves between the homepage hero/support and support/pathways sections.
- The fill uses the scoped `--parchment` custom property and matches the destination section in both Day and Tonight themes.
- Kept both SVGs hidden from assistive technology and outside the four semantic section landmarks. Removed only the straight border edges that would conflict with the wave joins.
- Added an automated homepage regression test. No content, service links, crisis numbers, runtime scripts, external assets or dependencies changed.


## 11 December 2026 · Card polish and trust badges

- Standardized hover and keyboard-focus card lift/shadow states for quick, pathway, discovery and support cards using the shared motion and shadow tokens.
- Added reduced-motion handling to remove vertical movement while preserving interaction feedback.
- Applied sage, apricot and lavender tints to the three homepage pathway cards, including Tonight-mode equivalents.
- Replaced the tagline's separator-delimited trust text with three icon-led, text-labelled badges. All wording is retained, and the existing secondary trust points remain.
- Added automated checks for tints, theme styles, badge content and icons, card interaction styles and reduced motion.


## 11 December 2026 · Shared footer redesign

- Replaced the inconsistent page footers with four grouped columns: Help, Explore, About and Legal, using a responsive four/two/one-column layout.
- Added a decorative SVG curve across the top of the footer. It is hidden from assistive technology and uses CSS colour values for Day and Tonight themes.
- Replaced the Women’s health draft link with a non-linked “Women’s health · In review” badge.
- Replaced the mailto problem-report link with an internal “Send feedback” link to the privacy contact section and added the site-team / non-helpline note.
- Added a privacy contact explanation that the static prototype has no feedback inbox or online form and does not send messages. Urgent support routes remain visible.
- Preserved existing footer disclaimers and page-specific notes verbatim; added automated checks for footer groups, feedback route, review badge, responsive layout and preserved text.


## 11 December 2026 · Agent skills and specialist review layer

- Expanded the project-local skills library to 11 entries: five upstream skill packages (including the two existing design skills) and six AARAMORA-authored skills.
- Added MIT-licensed accessibility, TDD and systematic-debugging source skills with license files, supporting references, pinned provenance and local adaptation notes.
- Added six AARAMORA skills for skill governance, static architecture, privacy/security, wellbeing content safety, India support-source verification and release QA.
- Added seven project-scoped Codex reviewer profiles for design, accessibility, privacy/security, wellbeing content, source verification, testing and documentation.
- Added a dated top-50 repository shortlist ranked by AARAMORA fit, plus install governance and attribution documentation. Reference-only repositories were not cloned or executed.
- Added regression coverage for skill metadata, license/support files, Codex agent definitions and the 50-repository catalogue.
- No package, runtime dependency, global CLI, browser binary, MCP server, cloud agent runtime, account, API, tracking or backend was added. The static site architecture and safety boundaries are unchanged.


## Wellbeing skills and specialist reviewers · 11 December 2026

- Added seven AARAMORA-authored skills for self-compassion/self-care, trauma-informed content, healthy relationships and communication, autonomy-supportive motivation, emotional regulation, grief/loss and peer support.
- Added seven read-only Codex reviewers for the matching editorial and safety domains. They inherit parent permissions and cannot provide clinical, legal or crisis-service approval.
- Added a 50-repository wellbeing and relationship research shortlist ranked by AARAMORA project fit, with explicit reference-only and non-audited status.
- Reviewed selected upstream relationship and emotional-support skill packs. Did not copy packs that adopt counselling roles, include memory/database/network capabilities, have internal-use-only or unclear license status, or publish unverified regional support contacts.
- Added a Windows PowerShell 5.1 resource validator so skills, agents and research-catalogue counts can be checked without the Python launcher.
- No site runtime or user-data behaviour changed. The site remains static and non-clinical, with the existing 14416 and 112 support references preserved.


## Quiet Space and final interaction polish · 11 December 2026

- Added an optional Quiet Space page with an original browser-synthesized ambient loop. Audio is silent until the visitor starts it; pause, stop and volume controls are available.
- Added a five-letter no-score word puzzle with keyboard-operable tiles, hint, reveal and reset controls.
- Added a four-step guided reflection worksheet. Answers remain in the open page only; there is no chatbot, AI model, remote submission or answer storage.
- Added explicit wording about the uncertain evidence for binaural beats and healing-frequency claims. Linked the WHO stress guide and published systematic reviews.
- Added two local skills, two Codex reviewers and a 12-repository supplementary search discovery section. No upstream audio or puzzle code was installed.
- Added the Quiet Space route to Tools and Gentle Activities, bumped the service worker cache to v4 and added regression tests.
- Existing static-site, non-clinical, privacy and human-support boundaries remain unchanged.

## 11 December 2026 · Quiet Space rotating word puzzle

- Replaced the fixed PAUSE board with a ten-word puzzle bank and a newly generated 5×5 letter grid on each fresh page load.
- Added a **New puzzle** action that chooses a different target from the current one and builds another connected path. **Reset puzzle** clears only the current selection; **Reveal the path** highlights a valid solution.
- Kept all paths to five distinct neighbouring cells, allowing horizontal, vertical and diagonal moves. The game remains optional and has no timer, points, streaks, play-history storage or analytics.
- Changed mobile puzzle actions to a two-column layout, collapsing to one column on very narrow screens.
- Bumped the service-worker cache from v4 to v5 so returning visitors receive the updated puzzle assets.
- Added regression checks for the rotating word bank, fresh board generation, reset/reveal/new-puzzle controls and the no-persistent-history boundary.
- GitHub Actions run 48648139236 passed: 147 website/content tests, 6 retrieval tests, JavaScript syntax, approved-only corpus build and catalogue validation. Manual browser and keyboard QA remains pending.

## 11 December 2026 · Cross-page visual refinement

- Added an editorial intro surface, four softly tinted activity cards and a two-column destination layout to Gentle Activities. Standardized its header brand mark with the rest of the site.
- Refined Quiet Space panel hierarchy, target-word styling and puzzle action alignment. New puzzle, hint, reveal and reset now sit in a balanced two-column control group on desktop and mobile.
- Added a restrained reflection step-position line, widened the response field, and preserved the always-visible human-support and privacy notes. The indicator reports location only, not a score or completion reward.
- Added matching Tonight-mode surfaces, narrow-screen breakpoints and focus feedback on homepage cards. The existing homepage hero art and section structure were retained.
- Added regression tests for the new layouts and style states. Manual browser and assistive-technology checks remain pending.

## 11 December 2026 · Relationship Corner Tonight mode

- Added a complete page-specific Tonight palette to Relationship Corner's inline stylesheet. Safety and support panels, form controls, quiz/results, guide cards, communication practice, concept search/library and footer now have dark-theme surfaces and readable text.
- Added dark native form-control rendering and a distinct keyboard focus outline.
- Added a regression test covering the page toggle and custom dark-theme surfaces. Manual browser, contrast and assistive-technology checks remain required.
- GitHub Actions run 48835741435 passed 150 website/content tests and 6 retrieval tests, plus JavaScript syntax, approved-only retrieval-index build and catalogue validation. Manual browser and assistive-technology checks remain pending.

## 12 December 2026 · Whole-site browser accessibility regression gate

- Added a pinned Playwright 1.66.0 + axe-core 4.14.1 Chromium audit to CI for 18 static routes.
- The audit checks WCAG 2.0/2.1/2.2 A/AA rules in Day and Tonight modes where available, skip/main/title/lang semantics, reduced-motion behavior, same-origin HTTP/page errors, mobile menu Escape/focus return and horizontal overflow at five CSS widths.
- CI uploads a JSON report. The initial workflow run is pending; manual assistive-technology and human zoom reviews remain separate requirements.
- GitHub Actions run 48986839523 passed: 155 website/content tests, 6 retrieval tests, Quiet Space JavaScript syntax, approved-only retrieval-index build and catalogue validation. The Chromium audit covered 18 routes / 35 axe scans with zero violations, and checked five viewport widths. Its 47 incomplete axe items and all assistive-technology / zoom / native-language reviews remain manual requirements.

## 12 December 2026 · Key interaction browser checks

- Extended the Chromium audit to exercise Reading Library format/search/language/reset flows, Relationship Corner safety guidance/reset/route selection, Quiet Space changing puzzle/hint/keyboard/reveal/reset controls, and Tools Tonight-mode synchronization and display-preference persistence.
- Used synthetic values only; no real user entries or wellbeing notes were submitted.
- GitHub Actions run 48987382656 passed 13/13 interaction checks, 18 routes, 35 axe scans with zero violations, 156 website/content tests, 6 retrieval tests, JavaScript syntax, approved-only retrieval-index build, local lexical retrieval and catalogue validation. The report retains 47 axe incomplete items for human review; manual screen-reader, forced-colours, zoom, cultural and clinical reviews remain open.