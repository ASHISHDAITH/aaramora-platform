# AARAMORA automated accessibility baseline

**Audit date:** 17 December 2026  
**Target:** Cloudflare PR preview for AARAMORA, `https://d83bdc02-aaramora-platform.noa660219.workers.dev`  
**Source snapshot:** PR #86 preview commit `fbcb812`  
**Method:** Chromium + axe-core, checking WCAG 2.0/2.1/2.2 A and AA tags plus axe best-practice rules.  
**Scope:** 21 public and utility routes at 1365 × 900 CSS px.

## Result

The automated scan completed on all 21 routes. It found four rule categories:

| Rule | Impact | Reported node instances | Routes |
|---|---|---:|---:|
| `color-contrast` | Serious | 245 | 20 |
| `label-content-name-mismatch` | Serious | 9 | 1 |
| `heading-order` | Moderate | 2 | 2 |
| `aria-allowed-role` | Minor | 3 | 1 |

The contrast scan found 48 distinct foreground/background color pairs below the required 4.5:1 threshold for normal text. Node counts include repeated shared components across pages; they are not 245 unique component designs.

## Priority findings

### P0/P1: Contrast

Repeated shared-component issues include:

- Support verification text: `#5d7166` on `#e8efe7`, 4.46:1.
- Service metadata: `#687c70` on `#fffefa`, 4.42:1.
- Reading Library descriptive labels: `#60756a` on `#edf2ea`, 4.35:1.
- Reading Library active count pill: white on `#648273`, 4.21:1.
- Other low-contrast labels occur in Relationship Corner, Faith & Wisdom, Women's Health, Yoga & Breath, and tool cards, including several combinations below 4:1.

Fix shared palette tokens and component selectors first. Re-run the full scan in both Day and Tonight themes, and check gradients, hover, focus, disabled and selected states. Do not apply a blanket color override without visual review.

### P1: Reading Library accessible names

Nine `label-content-name-mismatch` nodes were reported on the format filter buttons. The buttons use `aria-label` while also displaying a text label and a visible count. Review the computed accessible name and visible text together; prefer a name that contains the complete visible label and count, or remove redundant `aria-label` values and use visible text plus an appropriately hidden count.

### P2: Homepage ARIA roles

Three homepage pathway anchors use `role="listitem"` directly on `<a>`. Use native list structure (`<ol><li><a>`) or remove the invalid role if list semantics are not intended.

### P2: Heading order

- `research.html`: “What does the memory research actually say?” is an `h3` without the expected preceding `h2` hierarchy.
- `offline.html`: “Tele-MANAS” is an `h3` directly beneath the page-level heading structure. Review the intended section hierarchy and use sequential heading levels.

## Limitations

- This is an automated axe-core scan, not a WCAG conformance certification.
- The scan was run in the Day theme at one desktop viewport. The browser QA separately tested responsive widths, but the axe scan did not cover all widths or both themes.
- Automated checks cannot establish meaningful screen-reader usability, keyboard-only task completion, reading order quality, plain-language comprehension, crisis-flow safety, or suitability for users with cognitive and sensory disabilities.
- Human keyboard, zoom/reflow, screen-reader, mobile assistive-technology and lived-experience review remain required.
- The scan used the PR preview before the subsequent Open Library CSP allowlist update; the accessibility findings are source/content findings and should be rechecked on the refreshed preview.

## Release gate

Do not claim WCAG 2.2 AA compliance until serious and moderate findings are remediated, the scan is clean or exceptions are explicitly justified, and manual assistive-technology review is completed. Preserve the current privacy-first and mental-health safety requirements during remediation.
