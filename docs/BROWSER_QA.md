# AARAMORA browser QA

## Purpose

This document records the real-browser checks used for the static AARAMORA site. The checks are intended to catch layout, keyboard, interaction, privacy-boundary and common accessibility regressions before a release.

## Automated Chromium coverage

The GitHub Actions workflow `.github/workflows/content-checks.yml` runs `tests/browser_smoke.py` using a local-only Python HTTP server and headless Chromium.

The browser suite covers:

- Quiet Space at desktop width and mobile widths of 390px and 360px.
- Gentle Activities at mobile widths of 390px and 360px in day and Tonight modes.
- Homepage at 390px in day and Tonight modes.
- New puzzle, different-word selection, reset, hint, reveal and selection after reveal.
- Four-step reflection, progress indicator, review, per-answer editing, clear and reload behavior using synthetic test notes only.
- Human-support notice visibility, sound-off default, no iframe, no remote JavaScript runtime and no POST requests.
- No unexpected fixed-position page controls. The documented Get help and Tonight controls are permitted; the grey floating icon seen in a personal browser capture is not present in the app source or clean Chromium page DOM.
- Mobile horizontal overflow, responsive puzzle action columns, navigation toggle, skip-link focus and reduced-motion preference.
- Tonight mode on Quiet Space and Gentle Activities.

The browser run blocks all external network requests. This makes tests deterministic and verifies that core behavior does not require a third-party widget, chatbot, analytics service or remote script. Web-font requests are therefore blocked in CI and the browser uses the local fallback font stack.

## Automated accessibility scan

The same Chromium run injects pinned axe-core 4.14.1 locally and runs its WCAG 2.0, WCAG 2.1, WCAG 2.2 A/AA and best-practice rule tags on the homepage day and Tonight states, Quiet Space day and Tonight states, and Gentle Activities day and Tonight states at both mobile widths.

An axe pass is not proof of WCAG conformance. Automated tools cannot fully assess meaning, usability, keyboard sequences, screen-reader experience, visual order or every contrast situation. Manual assistive-technology review remains necessary.

## Reproducing locally

Install the pinned Python browser tool and Chromium:

```powershell
python -m pip install playwright==1.66.0
python -m playwright install chromium
npm install --prefix "$env:TEMP\aaramora-browser-tools" --no-save --no-audit --no-fund axe-core@4.14.1
$env:AXE_CORE_JS = Join-Path $env:TEMP "aaramora-browser-tools\node_modules\axe-core\axe.min.js"
$env:AARAMORA_ARTIFACT_DIR = Join-Path $env:TEMP "aaramora-browser-qa"
python .\tests\browser_smoke.py
```

The script starts and stops its own local server. It does not write test notes to browser storage or transmit them.

## Evidence and limitations

GitHub Actions run [48833022504](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/48833022504) passed 149 website/content tests, 6 retrieval tests, JavaScript syntax validation and all 4 Chromium browser-test methods, including axe-core scans. The workflow uploads desktop, mobile and theme screenshots as the `aaramora-browser-qa` artifact for seven days. The artifact is [available here](https://github.com/ASHISHDAITH/aaramora-platform/actions/runs/48833022504/artifacts/16549881051) and expires 18 December 2026.

Current automated coverage is Chromium only. It does not replace manual testing in Edge with extensions enabled, Firefox, Safari/WebKit, iOS/Android devices, screen readers, sound playback at real listening volume, or service-worker offline operation. A browser extension may inject an overlay that does not exist in the site's own DOM. The axe scan is automated issue detection, not WCAG certification.

No clinical, safeguarding, legal or emergency-service endorsement is implied by technical test results.
