---
name: reading-library-qa
description: Run release checks for AARAMORA Reading Library catalogue integrity, responsive grids, source links, image provenance, accessibility and service-worker caching.
---

# Reading Library Quality Gate

Use after any Reading Library design, metadata, image, CSS, JavaScript or service-worker change.

## Source and catalogue gates

- Confirm the 49-record baseline and all record IDs remain unchanged unless the task explicitly adds/removes records.
- Confirm the original nine section anchors and Faith & Wisdom routes.
- Verify search, combined filters, language aliases, sorting and reset.
- Verify category/tradition labels do not invent a religious canon, translation or edition.
- Check every image URL exists and its type/credit/alt text accurately distinguishes exact cover, title page, folio, original art and category illustration.
- Check each access button's verb against the actual source: read online, borrow, download at source, discover catalogue or external purchase.

## Layout and accessibility gates

- Preserve AARAMORA tokens: paper #F6F3EB, ink #203C34, forest #20483D, sage #E8EEE6, parchment #F7F0E4, border #D9E1D8.
- Verify the 12-column page structure, 3/2/1 catalogue grid and current quick-browse grid rules.
- Test widths 1440px, 1024px, 768px, 390px and 320px; check overflow and card consistency.
- Test visible focus, keyboard operation, semantic headings, labelled search/filters, 44px touch targets, reduced motion, forced-colour mode and 200%/400% zoom.
- Screen-reader testing must be reported separately from automated source assertions.
- Never claim visual/browser/assistive-tech testing was performed unless actual results were observed.

## Delivery

- Run the page/content checks; inspect the GitHub Actions results on the exact PR head.
- Verify preview HTML, CSS, JS, data and every local artwork asset return HTTP 200.
- Check service-worker cache version and precached asset list.
- Keep production unchanged until explicitly authorized.
- Update `brain.md`, `docs/QA_RESULTS.md`, the design/research docs and PR verification notes.
