# Reading Library release gates

Last updated: 14 December 2026
Status: merged to `main` at `6ba296924d3df30c88809211ea4f8045fa6d7752` (PR #43)

This register distinguishes automated evidence from human approval. A passing static test is not a WCAG conformance claim or a cultural/religious endorsement.

## Image provenance and rights

| Artwork | Current evidence | Release status |
|---|---|---|
| JPS Tanakh 1917 title page | Wikimedia Commons record identifies the 1917 JPS scan, Internet Archive as source, Jewish Publication Society as author, and public-domain status in the United States. Commons warns status may differ outside the US. | Source record linked in the page. India-specific legal review and exact local-asset/source correspondence remain open. |
| Hindu, Sikh, Islamic, Christian, Buddhist and Jain artwork | Local first-party files are present and captions identify title-page/manuscript/contextual-art roles. Their exact source files, authors, dates and territorial rights still need a complete per-asset record. | Do not claim blanket public-domain or reuse permission. Complete a per-file provenance and licence review before production redistribution. |
| Reading Room hero | Existing project artwork with its current in-page credit. | Retain existing credit; verify the original creation record remains in the project asset register. |

## Automated checks added / available

- All seven tradition destinations and local preview files are asserted by the Reading Library regression suite.
- Meaningful tradition artwork must have non-empty alternative text.
- The Faith and Wisdom page contains visible focus treatment, forced-colour fallbacks and narrow-screen responsive rules.
- The Jewish preview links directly to its Commons source record and distinguishes the image from Sefaria's text library and text-version rights.
- Existing CI remains the authority for static content checks; browser-based checks at real 200%/400% zoom and assistive-technology use are not inferred from these assertions.

## Manual sign-off still required

| Gate | Required evidence | Status |
|---|---|---|
| India-specific image rights | Qualified legal review of each image and exact derivative file | Open |
| Cultural/religious review | Independent reviewers familiar with Hindu, Sikh, Islamic, Christian, Buddhist, Jain and Jewish traditions; written feedback and corrections | Open |
| Keyboard | Fresh deployed preview, complete tab/shift-tab and activation test; no traps; skip link focus | Open |
| Screen readers | NVDA/Firefox and NVDA/Chrome; VoiceOver/Safari and iOS; TalkBack/Chrome | Open |
| 200% and 400% zoom | Real browser zoom, reflow, no lost controls or two-axis scrolling for ordinary content | Open |
| Forced colours | Windows High Contrast/forced-colours browser session; text, image boundaries, links and focus remain perceivable | Open |
| Contrast and target size | Measured contrast for all themes/states and pointer target audit | Open |

## Release rule

Do not mark these gates complete based on automated checks alone. Do not merge as fully reviewed or publish a conformance statement until the rights and independent human-review gates are signed off. Preview deployment may be used for review; production deployment remains a separate approval.


## Production verification — 14 December 2026

- Production Vercel deployment for the merge commit above is `READY`.
- `/reading-library` and `/faith-and-wisdom` returned HTTP 200.
- All nine tradition-related image assets and the Reading Library hero image returned HTTP 200 with `image/webp`.
- The live pages contain all seven tradition sections and meaningful image alt text. The served source contains desktop/tablet/mobile CSS breakpoints, reduced-motion rules, visible focus styles and forced-colour fallbacks.
- GitHub Actions push workflows for the production merge commit passed.
- No real browser device emulation, 200%/400% zoom, keyboard, NVDA, VoiceOver or TalkBack session was performed during this verification. These remain open manual sign-off gates, along with India-specific rights review and independent cultural review.
