# AARAMORA accessibility test plan

Target: WCAG 2.2 AA. This checklist is a test plan, not a claim that a formal audit has passed.

## Browser matrix

Run current Chromium and Firefox desktop; include Safari/iOS and Chrome/Android for the human review. Test 320 CSS px and 1280 CSS px. Repeat each route in Day and Tonight themes.

## Pages and states

- [ ] Home, Get Help, Understand, Tools, Check-ins, Relationships, Reading Library, Yoga & Breath, Gentle Activities, Access Map, Trust and Privacy.
- [ ] Draft pages remain noindex and are clearly labelled Draft.
- [ ] Navigation collapsed and expanded at 320px.
- [ ] Every native details/summary guide closed and open.
- [ ] Relationship glossary search: match, no match, clear.
- [ ] Reading catalogue: JavaScript enabled and disabled, filter results and empty state.
- [ ] Safety Plan: all fields blank, partial fields, copy, download, print and cancel/confirm clear.
- [ ] Gentle Activities: timer start/pause/reset and thought field refresh/leave behaviour.
- [ ] Offline banner online/offline; Get Help and Tools served from the service-worker cache.

## Keyboard and screen reader

- [ ] Tab order follows the visual reading order.
- [ ] Skip link is first and moves focus to the main content.
- [ ] Focus remains visible on all controls in both themes.
- [ ] Menus open/close with keyboard; Escape closes the mobile menu.
- [ ] Tables use caption/headers and are scrollable without trapping focus.
- [ ] Copy, filter and timer status messages use an appropriate live region.
- [ ] Forms have programmatic labels and instructions.
- [ ] Test with NVDA + Firefox/Chrome, VoiceOver + Safari and TalkBack + Chrome.
- [ ] All meaningful images have useful alt text; decorative SVGs are hidden from assistive technology.
- [ ] Video has captions and a transcript where speech is present.

## Visual and interaction checks

- [ ] No horizontal scrolling at 320 CSS px in either theme.
- [ ] Text remains usable at 200% and 400% zoom.
- [ ] Minimum 44×44 CSS px interactive targets where feasible.
- [ ] Text contrast 4.5:1 normal and 3:1 large.
- [ ] Forced-colors mode preserves visible boundaries and focus.
- [ ] `prefers-contrast: more` increases clarity without hiding content.
- [ ] `prefers-reduced-motion: reduce` removes nonessential transitions and smooth scrolling.
- [ ] No layout shift from images or font loading.
- [ ] No auto-playing sound, flashing or required motion.
- [ ] Crisis numbers remain readable and tappable without JavaScript.

## Self-hosted font handoff

The live source currently uses system fonts and has no WOFF2 bundle. Do not add a remote font service. After checking the licences and downloading the official WOFF2 files, place the chosen static files under `assets/fonts/` and add a local `@font-face` declaration, for example:

```css
@font-face {
  font-family: "Atkinson Hyperlegible";
  src: url("/assets/fonts/atkinson-hyperlegible-regular.woff2") format("woff2");
  font-style: normal;
  font-weight: 400;
  font-display: swap;
}
@font-face {
  font-family: "Atkinson Hyperlegible";
  src: url("/assets/fonts/atkinson-hyperlegible-bold.woff2") format("woff2");
  font-style: normal;
  font-weight: 700;
  font-display: swap;
}
```

Download the regular and bold WOFF2 static files from the official Atkinson Hyperlegible project/release. Confirm the included licence and retain its notice. Fraunces or Source Serif can be considered separately for headings; do not substitute font files from an unverified mirror.

## Deployment cache note

The service worker cache key is `aaramora-support-v4` in `service-worker.js`. Increment the trailing version (`v5`, `v6`, and so on) whenever cached core content or asset paths change. The activation handler removes older `aaramora-` caches.
