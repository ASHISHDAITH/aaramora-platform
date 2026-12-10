---
name: release-qa
description: Run AARAMORA's static-site regression, accessibility, privacy and documentation release checks without adding dependencies or overstating verification.
---

# AARAMORA release QA

Use for a release candidate, a completed task or a pull-request review.

## Preflight

- Read AGENTS.md, the active Kiro task and relevant requirements, brain.md, and the affected design/content documentation.
- Check the branch, base commit, status and full diff. Protect .env.local, .vercel/, local work and stashes.
- Confirm scope and identify safety-critical content touched.

## Verification

1. Run the existing Python test workflow using the project's documented command or GitHub Actions.
2. Check HTML routes, internal fragment targets, local asset paths, service-worker cache entries and metadata for files changed.
3. Check keyboard paths, landmarks, heading order, skip links, visible focus and reduced-motion rules for affected components.
4. Check Day and Tonight styles, responsive layouts and no horizontal overflow where browser tooling is actually available.
5. Check no unsupported storage, transmission, tracking, remote runtime dependency or clinical claim was introduced.
6. Verify required project documentation and task status are updated.
7. Review the final diff for unrelated edits, missing attribution, secrets or accidental content loss.

## Honest reporting

Record exact commands and their results. Separate automated CI, local unit tests, static inspection and browser/manual checks. Never claim a screenshot, screen-reader, keyboard, mobile, performance or browser test passed unless it was actually run.

If a tool is unavailable, record the unverified check and a practical manual test. Do not install a browser, package or global CLI just to turn an unverified check into a claimed pass.
