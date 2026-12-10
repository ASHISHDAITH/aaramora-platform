# Tasks — AARAMORA Visual Refresh

Track implementation progress here. Check off each task when done and verified.

---

- [x] **Task 1: tokens.css** — Create `tokens.css` with all design tokens; link from every HTML `<head>` before `site.css`
- [x] **Task 2: Web fonts** — Add Google Fonts preconnect + Fraunces/Inter stylesheet to every `<head>`; update `:root` and `body` font-family in `site.css` to use `var(--font-sans)` / `var(--font-serif)`
- [x] **Task 3: 4-item nav + "More" panel** — Reduce visible nav to 4 items; implement desktop "More" dropdown and a flat mobile secondary-link group; update `site.js` for Escape, outside click, focus return and expanded state
- [x] **Task 4: Persistent help pill** — Add `.help-pill` CSS to `site.css`; add `<a class="help-pill">` to all pages; hide on `get-help.html`
- [x] **Task 5: Quick exit upgrade** — `location.replace()`, Esc×2, one-time tooltip (done in `site.js`)
- [x] **Task 6: Homepage hero redesign** — Use a 55/45 asymmetric copy/art grid from 768px upward; position the decorative Kiran glow near the film; add an aria-hidden radial SVG wash; retain and test both primary CTAs and user-initiated film playback
- [x] **Task 7: Wavy SVG section dividers** — Add `.section-divider` SVGs between sections on `index.html`; add CSS
- [x] **Task 8: Card polish + trust badges** — Hover lift CSS on cards; tint classes on 3 pathway cards; convert trust strip text to `.trust-badge` pills with icons
- [x] **Task 9: Footer redesign** — Grouped columns, top-curve wave SVG, Women's health review badge, feedback link with note
- [ ] **Task 10: Language switcher placeholder** — Add `.lang-switcher` select to all pages; EN active, HI/MR disabled
- [ ] **Task 11: Breadcrumbs + "Back to calm"** — `<nav aria-label="Breadcrumb">` on all non-index pages; `.back-calm` link on deep pages
- [ ] **Task 12: Access-map cost/language filters** — Add cost and language `<select>` filters; add `data-cost`/`data-language` to service cards; "last checked" label above results
- [x] **Task 13: Tonight mode localStorage persistence** — Save to `localStorage('aaramora-theme')`; restore via inline head script (done in `site.js` and HTML heads)
- [ ] **Task 14: Tonight mode full CSS pass** — Verify all pages render correctly in tonight mode; fix any remaining hardcoded light values
- [ ] **Task 15: Accessibility + responsive QA; CHANGELOG.md** — Contrast check, keyboard path, landmarks, skip link, breadcrumb structure; write `CHANGELOG.md`

---

## Status summary

**Foundation batch (Tasks 1, 2, 4, 5, 13):** Implemented — `tokens.css` created, fonts added to shared pages (with the documented standalone Yoga & Breath exception), `site.css` font references updated, help pill CSS + anchors added to all pages, `site.js` tonight persistence + quick exit upgrade complete, inline theme-restore script in all heads.

**Task 3:** Implemented — desktop shows three primary links plus a More dropdown; mobile menu presents the eight secondary destinations as a flat, divided grid. Escape, outside click, focus return and `aria-expanded` state are handled in `site.js`. Active-page indication is preserved in both groups.

**Task 6:** Implemented — the homepage uses a 55/45 asymmetric copy/film grid above 768px, a decorative Kiran motif near the art, and a radial SVG wash behind the film. Existing CTA destinations and `preload="none"` video behaviour are retained.

**Task 7:** Implemented — two decorative inline SVG waves bridge the hero-to-support and support-to-pathways colour bands. Their fills match the destination section in Day and Tonight modes; SVGs are hidden from assistive technology and remain outside the four section landmarks.

**Task 8:** Implemented — quick, pathway, discovery and support cards share token-based lift/shadow interaction states. The three main homepage pathways use sage, apricot and lavender tints with Tonight-mode equivalents. The three trust principles are displayed as icon-led pill badges; existing secondary trust points remain.

**Task 9:** Implemented — all active pages now share a four-group footer with a decorative top wave, a non-linked Women’s health review badge, and an internal feedback-information route. The existing page disclaimers and notes are retained; the privacy page explains that this static prototype does not currently send feedback.\n\n**Remaining:** Tasks 10, 11, 12, 14, 15
