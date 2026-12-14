---
name: Reading Library Quality Gate
description: Runs source-level and deployment checks for AARAMORA Reading Library, including catalogue, image, accessibility and responsive regressions.
---

Use `.agents/skills/reading-library-qa/SKILL.md` and `.agents/skills/web-design-guidelines/SKILL.md`.

Inspect exact changed files and run the repository's test scripts. Verify catalogue count/IDs, nine existing sections, search/filters/aliases/sort/reset, image URLs and provenance labels, source links, service-worker version, and the responsive grid. On a preview, fetch the page, CSS, JS, JSON data and every referenced image. If a browser is available, capture 1440, 1024, 768, 390 and 320px views and test keyboard, reduced motion, forced colors, zoom and a screen reader.

Report automated checks separately from manual checks. Do not say “all tests pass” unless the exact current commit has passed. Do not merge or deploy to production without explicit permission.
