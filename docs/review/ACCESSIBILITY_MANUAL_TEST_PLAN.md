# AARAMORA Reading Library — manual accessibility test plan

Last prepared: 24 November 2026. This is a test plan, not a conformance statement.

## Already checked automatically

- axe-core 4.10.3: zero reported violations in the previous production audit.
- Browser widths 1280, 768, 390, 360 and 320 CSS px: no horizontal overflow in the previous browser audit.
- Keyboard first Tab reaches the skip link and Enter follows it to main content.
- Chromium accessibility tree exposed main, banner, contentinfo, a searchbox, status region and seven named comboboxes.
- Results paragraph uses role=status and aria-live=polite.
- Updated catalogue renders BCP 47 language tags and an explicit RTL wrapper for the Urdu native title.
- Forced-colors and larger focus target CSS fallback rules have been added; re-test in a fresh production browser after deployment.

## CI browser audit added · 12 December 2026

The repository now includes `scripts/a11y-browser-audit.cjs`, run by `.github/workflows/content-checks.yml` with pinned Playwright 1.66.0 and axe-core 4.14.1. It opens 18 static routes in Chromium, runs axe against WCAG 2.0/2.1/2.2 A/AA tags in Day and Tonight themes where available, checks page errors and same-origin failed responses, verifies skip-link targets/main landmarks/reduced-motion behavior, exercises the shared mobile menu with Escape, and checks horizontal overflow at 1280, 768, 390, 360 and 320 CSS px. The JSON report is uploaded as a CI artifact. Latest run [48986839523](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/48986839523) completed 18 routes and 35 axe scans with zero violations. It also reported 47 incomplete axe checks for manual review; these are not violations and must not be represented as passing checks.

This automation does not test NVDA, VoiceOver, TalkBack, human 200% text resize/400% zoom, native-language pronunciation, cultural/clinical review or real-device behavior.

## Automated feature-interaction checks · 12 December 2026

GitHub Actions run [48987382656](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/48987382656) passed 13/13 automated feature-interaction checks using synthetic, non-personal test values:

- Reading Library: select the Books format chip, search for Marathi, apply the Marathi language filter and clear all filters back to the full catalogue.
- Relationship Corner: submit the safety form with a synthetic Yes value, confirm the private-support guidance appears, reset the form and select the safety guide route.
- Quiet Space: request a new target word, open the hint, select a letter with the keyboard, reveal the five-cell path and reset the puzzle.
- Tools: verify the inline and floating Tonight mode controls stay synchronized, the display preference survives a page reload and toggling from either control updates both.

These are automated functional checks, not clinical or usability validation. They do not submit real user information and do not prove that a person using assistive technology can understand the output.

## Human testing still outstanding

| Environment | Required tester | Minimum task set |
|---|---|---|
| Windows + Firefox + NVDA | NVDA user | Heading/list/landmark navigation; filters; status announcement; source links |
| Windows + Chrome + NVDA | NVDA user | Repeat primary browse/search/filter flow |
| macOS + Safari + VoiceOver | VoiceOver user | Rotor headings/links, language changes, bidi order, details/summary |
| iOS + Safari + VoiceOver | VoiceOver user | Touch exploration, focus order, zoom, language labels |
| Android + Chrome + TalkBack | TalkBack user | Swipe order, activate filters, change language, hear result count |
| Windows high contrast / forced colours | Low-vision user or experienced evaluator | Text/cards, borders, focus and source links |
| Browser 400% zoom or 320 CSS px | Low-vision tester | Reflow, visible focus, no loss of content or actions |
| Reduced-motion preference | Motion-sensitive user/evaluator | No essential content requires motion; no smooth-scroll dependency |

## Test scripts

1. From a fresh load, Tab once. Confirm the skip link is visible. Enter it and confirm main content receives focus or the main landmark is reached.
2. Tab through support links, primary navigation, hero links, search, all filters, clear-filters, sort, language-group details, result actions and footer. No focus trap or lost focus.
3. Type Marathi in search, then select Marathi in the language filter. Confirm results update and the result count is announced. Clear filters and verify the full set returns.
4. Select Manipuri and Meitei (Manipuri) separately. Both should match the NDLI record whose source label uses Manipuri (Meitei).
5. Select Urdu and inspect the Diwan-e-Ghalib heading. The original title should be announced in Urdu context and read right-to-left; the English descriptor must remain left-to-right.
6. Open and close language-group details without a pointer.
7. Confirm every external source link has a distinguishable accessible name, including language-group source links.
8. Inspect the page in screen-reader browse mode. Verify heading levels are logical and each card's title/metadata/source action order is understandable.
9. Test 200% text resize and 400% zoom / 320 CSS-pixel equivalent. No two-axis scroll for ordinary text, no clipped filter labels or result actions.
10. Turn on forced colours/high contrast and reduced motion. Confirm focus and boundaries remain visible and all essential functionality works.
11. Check language/script headings for pronunciation, diacritics and reading direction. A machine language attribute cannot verify text quality.

## Record results

For each run, record tester's name/permission to name publicly, assistive technology and version, OS/browser version, device, viewport/zoom, exact actions, expected/actual, severity, evidence, remediation owner, and re-test date. Do not record personal health information or infer a tester's disability. Use a compensated tester where possible.
