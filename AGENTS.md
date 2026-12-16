# AARAMORA agent instructions

## Root design system

- Read the root `design.md` before changing any public page layout, visual hierarchy, colour, typography, image or responsive behaviour.
- `design.md` is the visual source of truth for Sandhya Editorial, Signal Editorial, spacing, colour, typography, visual assets, responsive behaviour and accessibility standards.
- Every public route and 404/offline utility must have a meaningful, context-matched image, illustration or video poster. Do not use a repeated generic hero image to satisfy this rule.
- Original illustrations must be documented in `docs/IMAGE_CREDITS.md`, use first-party local assets, and state what they do not represent (real people, services, facilities or outcomes).
- The shared `.site-visual` component lives in `site.css`; avoid per-page duplicate implementations unless a genuinely different editorial composition is required.
- Preserve privacy, crisis routes, noindex/draft status and the static HTML/CSS/vanilla-JS architecture.

## Project architecture

- AARAMORA is a static, privacy-first HTML/CSS/vanilla JavaScript platform. Do not introduce React, Next.js, Tailwind, backend accounts or server-side personal data into this site unless explicitly requested.
- Keep shared navigation, skip link, Quick Exit, support contacts, footer, Tonight Mode and shared `site.css` contracts intact.
- Read root `brain.md` and relevant files under `docs/` before making architecture, design, taxonomy, data or release changes.
- After meaningful changes, update `brain.md` plus the corresponding design, research and QA documentation.

## Agent skills

Use the project-local skills under `.agents/skills/`:
- `frontend-design` for distinctive design planning and self-critique.
- `ui-ux-pro-max` for UI/UX pattern, UX, color, typography and interaction research. This project uses vanilla HTML/CSS/JS; do not apply Tailwind/React/Next.js implementation advice.
- `web-design-guidelines` for final accessibility, interaction and responsive review.
- `book-catalogue-research` for bookstore/library benchmarking and responsible source research.
- `book-cover-provenance` for exact book image and source matching.
- `reading-library-qa` for release gates.
- `aaramora-seo-aeo-geo` for canonical metadata, crawl rules, structured data, sitemap and answer-engine discoverability.

## Reading Library invariants

- Follow root `design.md` for the shared palette: paper `#F6F1E7`, surface `#FFFEFA`, ink `#253A30`, forest `#25483A`, muted `#536157`, sage `#E4EADF`, line `#D8DFD4`, turmeric `#D7A12C`, focus `#17608C`. Keep page-specific semantic colours only where they communicate a real content category or safety state.
- Preserve the 49 catalogue IDs and source links unless explicitly authorized to change the catalogue.
- Keep tradition, subject, language, script, content type, edition and access mode distinct; do not flatten religious texts into generic “spirituality”.
- Do not imply that online reading permits download, redistribution or reuse.
- Do not label original AARAMORA art or category illustrations as publisher covers.
- Do not re-use competitor book cover images, logos, text or code without permission.
- Distinguish publisher cover, digitised title page, manuscript folio, original AARAMORA artwork and category illustration.
- The page must work at desktop, tablet and mobile widths without disabling browser zoom.

## Research and source use

- Public website research is for observing information architecture and UX patterns. Do not bulk scrape, bypass access controls, or ignore site terms/API limits.
- Prefer official catalogue/API records. Store stable identifiers, exact edition match, source link, access method, rights status and verification date.
- Do not invent author, edition, identifier, cover URL, language, scripture classification or access rights.

## Release safety

- Work on a feature branch and use a pull request. Do not commit directly to `main`.
- Do not merge or deploy to production without explicit user authorization.
- A preview being READY is not the same as visual QA or production release.


## Codex subagents

Project-scoped Codex agent definitions live under `.codex/agents/*.toml`. Use the narrowest read-only specialist for parallel research/review:
- `book_catalogue_researcher`
- `book_cover_curator`
- `reading_library_design_reviewer`
- `reading_library_quality_gate`
- `aaramora_discoverability_auditor`

Delegate independent read-heavy work in parallel, wait for all agents, then reconcile evidence in the main worker. Do not assign parallel write tasks to the same files. All subagents inherit the parent permission policy; the checked-in specialist agents are explicitly read-only. Their native Codex config is separate from the `.github/agents/*.agent.md` GitHub Copilot profiles.
