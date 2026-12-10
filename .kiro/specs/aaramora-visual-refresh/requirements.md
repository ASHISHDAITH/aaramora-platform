# Requirements Document

## Introduction

This document specifies requirements for the AARAMORA visual refresh — a design-system foundation and UX improvement pass on the existing static site (HTML/CSS/JS, deployed on Vercel).

**Project:** AARAMORA — India-focused mental wellbeing and human-support navigation  
**Non-negotiables:** See `.kiro/steering/design-principles.md` §1. Crisis wording, support numbers, source links and the footer disclaimer are frozen — restyle only, never rephrase.

---

## Requirements

### REQ-01 · Design token system

A single `tokens.css` file at the repository root defines all CSS custom properties for colour, typography, spacing, radius, shadow and motion. Every HTML page imports it via `<link rel="stylesheet" href="/tokens.css">` placed immediately before `<link rel="stylesheet" href="/site.css">`. After migration, `site.css` references tokens (e.g. `var(--forest)`) rather than hard-coded values wherever the token exists. Tonight-mode overrides live in `tokens.css` on `body[data-theme="tonight"]`.

**Acceptance:** `tokens.css` exists and is linked from all 16 HTML pages. `site.css` has no colour literals for the primary palette in component rules added after migration.

---

### REQ-02 · Web fonts (Fraunces + Inter)

Every HTML `<head>` includes:
1. `<link rel="preconnect" href="https://fonts.googleapis.com">`
2. `<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>`
3. A single Google Fonts stylesheet loading Fraunces (ital, opsz, wght 400/500/700) and Inter (400/600/700/800) with `display=swap`

`tokens.css` defines `--font-serif` (Fraunces → Georgia fallback) and `--font-sans` (Inter → Noto Sans → system-ui). `site.css` `:root` and `body` font-family use `var(--font-sans)`. All heading rules use `var(--font-serif, Georgia, serif)`. Body size 17px, line-height 1.65. Devanagari-safe (Noto Sans Devanagari in fallback stack, line-height 1.75 on `.lang-devanagari`).

**Acceptance:** Opening any page shows Fraunces headings and Inter body. Fonts load with `font-display:swap` (no FOIT). No layout shift > 0.1 from font load.

**Standalone-page exception:** `yoga-and-breath.html` remains intentionally self-contained and must not load remote runtime assets. It uses its existing local/system font stack rather than the shared Fraunces and Inter web-font request. This preserves that page's no-external-runtime-assets release gate.

---

### REQ-03 · 4-item navigation with "More" panel

Visible nav items reduce to 4: **Get help now · Understand · Tools · More ▾**

The "More" panel contains: Relationship Corner, Reading Library, Trust, Yoga & Breath, Gentle activities, Research, Community, Access Map. On desktop it is a `<details>`/`<summary>` dropdown within `.header-inner`. On mobile (≤820px) the existing mobile menu grid already handles all items — the "More" group is visually separated with a divider. Keyboard: `Escape` closes the panel, focus returns to the "More" summary. `aria-haspopup="true"` on the summary element. All panel links have correct `aria-current="page"` on the active page.

**Acceptance:** Only 4 items visible in desktop header. All 8 "More" destinations reachable by keyboard. Panel closes on Escape and outside click. Mobile menu unchanged in behaviour.

---

### REQ-04 · Persistent help pill

A fixed `.help-pill` element appears on every page:
- **Mobile:** `position: fixed`, bottom-right (above Tonight toggle), terracotta background (`--terracotta`), white text, min 44px touch target
- **Desktop (≥820px):** inline in header, to the right of the nav
- Labelled "Get help" with 🤝 emoji prefix and `aria-label="Get help now"`
- Links to `get-help.html`
- Hidden (`display:none`) on `get-help.html` itself (via `.page-get-help .help-pill`)

**Acceptance:** Pill visible on all pages except get-help.html. Passes 44px touch target. Contrast ratio white on terracotta ≥4.5:1.

---

### REQ-05 · Quick exit upgrade

The `.quick-exit` anchor on every page:
1. On click: calls `location.replace('https://www.bbc.co.uk/weather/1275339')` (not `href="about:blank"`)
2. Pressing Escape twice within 2 seconds triggers the same replacement (but only when no modal/nav is open)
3. On first focus per session, shows a one-time tooltip "Press to leave this page instantly" for 4 seconds (stored in `sessionStorage` key `aaramora-qe-seen`)

`href` attribute on the anchor itself may remain `about:blank` as the JS intercepts all clicks. The tooltip has `role="tooltip"` and is linked via `aria-describedby`.

**Acceptance:** Clicking Quick exit navigates away using `location.replace`. Two Esc presses within 2s also navigates. Tooltip appears once per session on focus. No change to the visible "Quick exit" text.

---

### REQ-06 · Homepage hero redesign

Asymmetric grid: copy block 55% / art 45% at ≥768px, stacked on mobile. Large Fraunces heading (existing copy preserved). Kiran glow element (`.kiran-glow` with turmeric text-shadow) floats near the art block. Soft SVG radial gradient wash `<svg aria-hidden="true">` behind the art. Two CTAs: primary "Explore the guides →" to `wellbeing.html`, secondary "Find human support" to `get-help.html`. Brand film stays in place but collapses below CTAs on mobile.

**Acceptance:** Copy/art ratio correct at 768px+. Kiran glow element present. Both CTAs present with correct targets. Existing heading copy unchanged. Film still loads only on press play.

---

### REQ-07 · Wavy SVG section dividers

Between alternating `--paper` / `--parchment` background bands on `index.html`, insert inline `<svg aria-hidden="true">` wave shapes as dividers. The waves are decorative only. They must not break landmark structure. `.section-divider` class; CSS fills use `var(--parchment)`.

**Acceptance:** Visible wave transition on index.html between sections. `aria-hidden="true"` on all divider SVGs. No change to section heading structure.

---

### REQ-08 · Card polish

- All `.quick-card`, `.pathway`, `.discovery-card`, `.support-card` gain `transition: transform var(--duration) var(--ease-out), box-shadow var(--duration) var(--ease-out)` and on `:hover` / `:focus-visible`: `transform: translateY(-4px)` and `box-shadow: var(--shadow-card-hover)`
- Three homepage pathway cards gain distinct tint classes: `.tint-sage` (sage background), `.tint-apricot` (amber/terracotta light tint), `.tint-lavender` (lavender tint)
- Trust strip: convert "Evidence-aware · Culturally considered · Privacy-conscious" text to three `.trust-badge` pill elements with inline SVG icons

**Acceptance:** Cards lift on hover. Trust strip shows three pill badges. No existing copy removed.

---

### REQ-09 · Footer redesign

- Grouped columns: Help, Explore, About, Legal (or equivalent)
- Soft top-curve: `<svg aria-hidden="true">` wave at top of footer
- "Women's health · draft" link becomes a `.badge-review` span with text "Women's health · In review" and no anchor (content not yet published)
- "Report a problem" mailto replaced with `<a href="privacy.html#contact">Send feedback</a>` followed by `<small>Your message goes to the site team, not a helpline.</small>`
- Disclaimer paragraph preserved exactly

**Acceptance:** Four footer column groups visible at ≥768px. Women's health shows review badge, not a live link. Feedback note present. Disclaimer unchanged.

---

### REQ-10 · Tonight mode localStorage persistence

`site.js` saves theme choice to `localStorage('aaramora-theme')` and restores on page load. Every `<head>` includes an inline script (after `<meta charset>`) that reads localStorage and sets `document.documentElement.dataset.theme` before first paint.

The head bootstrap reads only the non-sensitive `aaramora-theme` display preference. It must not read or write wellbeing form entries, journal text, safety-plan content or appointment-summary content. The standalone Yoga & Breath page may read this same theme key before first paint, but it must not write to browser storage.

**Acceptance:** Switching to Tonight mode on one page, navigating to another, still shows Tonight mode.

---

### REQ-11 · Language switcher placeholder

A compact `.lang-switcher` `<select>` in the header (between nav and quick exit on desktop; at the bottom of the mobile nav panel). English is the selected/active option. Hindi and Marathi options are present but `disabled` with text "(Coming after review)". No functional language change except what `site.js` already provides on `get-help.html`.

**Acceptance:** Switcher visible on all pages. Hindi/Marathi options disabled. No unreviewed translation text appears.

---

### REQ-12 · Breadcrumbs and "Back to calm"

All second-level pages (all pages except index.html) have a `<nav aria-label="Breadcrumb">` with `<ol>` markup and `aria-current="page"` on the last item. Deep pages (yoga-and-breath, womens-health, research, community, gentle-activities) additionally show a `.back-calm` link "← Back to home" at the start of `<main>`.

**Acceptance:** Breadcrumb nav present on non-index pages. Schema-valid `<ol>/<li>/<a>` structure. `aria-current="page"` on final crumb.

---

### REQ-13 · Access-map cost and language filters

Add two new `<select>` filters to `access-map.html`:
- **Cost:** All / Free / Low-cost / Not stated
- **Language:** All / English / Marathi / Hindi / Not stated

Filters work client-side by reading `data-cost` and `data-language` attributes on `.service-card` elements (populated from existing or added markup). "Source and last checked: 24 November 2026" label appears visibly above the results list.

**Acceptance:** New filters render. Filtering hides non-matching cards. Source/date label visible above results.

---

### REQ-14 · Accessibility baseline

Every page must pass:
- Text contrast ≥4.5:1 (body), ≥3:1 (large text, UI borders)
- Skip link navigates to `#main-content`
- All interactive elements reachable by Tab in source order, no keyboard trap
- `aria-current="page"` on active nav link
- `role="region"` or appropriate landmark on support ribbon
- No duplicate IDs on any page

**Acceptance:** `axe-core` or manual check: 0 violations on each page.

---

### REQ-15 · CHANGELOG.md

A `CHANGELOG.md` at the repository root lists every visual/UX change made in this refresh, with a clear note that crisis wording, support numbers, source links, and the footer disclaimer were deliberately left unchanged.

---

## Glossary

| Term | Meaning |
|---|---|
| Tonight mode | The site's optional warm-dark colour theme, toggled by the user and stored in `localStorage` |
| Kiran | The fictional light mascot (✺ symbol); never a chatbot or person |
| Design token | A named CSS custom property representing a single design decision (colour, size, duration, etc.) |
| Help pill | The persistent `<a class="help-pill">` link to `get-help.html` present on every page |
| Quick exit | The `.quick-exit` anchor that navigates away from the page immediately using `location.replace()` |
| Fraunces | The variable optical-size serif used for headings |
| Inter | The humanist sans-serif used for body text |
| Support ribbon | The `<div class="support-ribbon">` bar above the header showing Tele-MANAS and Emergency numbers |
| Parchment | The secondary background colour `#F1E6D3` used on alternating section bands |
| Non-negotiables | The seven rules in `.kiro/steering/design-principles.md` §1 that must never be broken |
