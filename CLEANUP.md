# AARAMORA site cleanup and migration record

Updated: 13 December 2026

## Current repository layout observed

The merged `main` branch is a flat static HTML/CSS/JavaScript site. It contains root-level page files, `site.css`, `site.js`, `service-worker.js`, and supporting data/assets. The proposed `src/`, `src/partials/`, `build.mjs`, `dist/`, and `CLEANUP.md` structure was not present in the repository snapshot used for this branch.

This pass does not invent a second source tree or switch Vercel to a generated `dist/` directory. Doing that safely requires the current local source bundle and a complete inventory of every page, asset, data file and route. Keep the root HTML as the current source of truth until that migration is designed and tested as a separate change.

## Implemented on this branch

- Added canonical URLs and clean internal links to the main public pages.
- Added `vercel.json` with clean URLs and first-party security headers.
- Updated sitemap routes to extensionless public URLs. Draft pages remain excluded.
- Updated Privacy to describe the theme preference key and actual provider-log caveat.
- Added a Trust Ledger page-review table, changelog and explicit ownership/feedback placeholders.
- Added the missing content and interactions on Gentle Activities: five-minute timer, optional 5-4-3-2-1 prompt and a non-persistent thought field.
- Added the Safety Plan values/reasons field, copy-as-text, .txt download and clear confirmation.
- Added an offline status notice and cached the Tools page in the service worker.
- Added a standalone 404 page that retains the crisis contact strip.
- Added a Node-only site invariant checker.

## Still needs source files or human review

- Confirm the real monitored feedback address: `[FEEDBACK_EMAIL_PENDING_CONFIRMATION]`. Do not turn this into a mailto link before it is confirmed.
- Confirm public project/founder attribution: `[FOUNDER_OR_TEAM_NAME_PENDING_CONFIRMATION]`. The GitHub repository account is not sufficient evidence of the public AARAMORA ownership statement.
- Assign named clinical and safeguarding reviewers and enter their approved names and dates in the Trust Ledger.
- Review the exact public suicide/self-harm wording before adding a section to Get Help. No new crisis wording is published in this change.
- Supply the current local source bundle before introducing `src/partials/` and `build.mjs`; do not overwrite newer unpushed files.
- Complete the Relationships split into Safety First, Reflections and Glossary as separately maintained pages.
- Move Faith and Wisdom to its own Reading Library page.
- Reorder Yoga and Breath to Safety, Practices, Audio, Evidence; collapse Evidence blocks.
- Add empty, optional phone, OPD hours, cost and language fields to Access Map data only after the source-data schema and verification process are agreed.
- Complete the full 320px/1280px keyboard, zoom, forced-colors and screen-reader checks in `docs/ACCESSIBILITY_TEST_PLAN.md`.
- Add WOFF2 assets only after selecting and checking licences for the exact font files. No font assets were fabricated or pulled from a third-party runtime.
- Perform a full manual check of the CSP against every live page and media route before production deployment.


## Follow-up page improvements · 13 December 2026

- Moved the sacred-text and faith/wisdom shelves out of Reading Library into the standalone `faith-and-wisdom.html` page. Reading Library now links to that route rather than duplicating the shelves.
- Added Faith and Wisdom to the public sitemap and the Node site invariant check.
- Reordered Yoga and Breath to put the safety note first, followed by practices and draft transcripts/audio information, then the evidence section.
- Converted all four Yoga evidence cards into collapsed native `details` disclosures. Evidence remains available without JavaScript.


## All-page crisis contact and noindex checker follow-up

- About, Trust, Privacy, Research, Community and Offline now show tappable Tele-MANAS 14416 and Emergency 112 links in their support area.
- The Node checker covers all 17 main/draft pages and separately checks 404 and offline utility pages for crisis links, titles, landmarks, H1 count and noindex status.
- Current CI checks on 13 December 2026 passed: 122 content/safety tests, six retrieval tests and the additional site-invariant workflow.
