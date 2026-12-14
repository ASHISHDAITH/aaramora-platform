---
name: web-design-guidelines
description: Review AARAMORA pages against the pinned Vercel Web Interface Guidelines and the project accessibility rules before changing or shipping UI.
---

# Web Design Guidelines

Use this skill for final UI review of AARAMORA pages, especially Reading Library and Faith & Wisdom.

## Required workflow

1. Read `references/command.md` before each audit. It is pinned to the upstream Vercel Web Interface Guidelines repository revision recorded in `UPSTREAM.md`.
2. Read the exact page HTML, page stylesheet, JavaScript, data schema and the shared `site.css` rules that affect the page.
3. Audit semantic structure, accessible names, keyboard behaviour, visible focus, contrast, form labels and validation, touch targets, reduced motion, image dimensions/alt text, lazy loading, responsive reflow, scroll/anchor offsets, search/filter state and empty/error states.
4. Report findings as `file:line`, ordered by severity, with the rule and a practical correction. Separate verified defects from checks that require a real browser or assistive technology.
5. Fix only findings supported by the source. Do not claim WCAG conformance from source inspection alone.
6. For visual QA, inspect at 1440px, 1024px, 768px, 390px and 320px; also test 200%/400% zoom, keyboard-only, forced colours and reduced motion when a browser is available.

## AARAMORA-specific invariants

- Preserve the established warm-paper, deep-ink, forest, sage, parchment and quiet-border palette.
- Preserve Quick Exit, support contacts, global header/footer, Tonight Mode, skip-link target and shared focus styles.
- The Reading Library uses 12-column page structure, 3/2/1 catalogue columns and its existing search/filter/language-alias/sort/reset behavior.
- Sacred text labels, translations, edition/folio provenance and rights status must remain accurate.
- No fake publisher covers, fabricated ratings, shopping claims or invented reading/borrow/download permissions.

## Limits

The upstream guideline checklist is a review aid, not a legal accessibility certification. Do not say that a page is compliant until the required manual checks have actually been run.
