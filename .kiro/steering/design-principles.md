# AARAMORA Design Principles

Applies to all visual, UX and content work on the AARAMORA static site.
Read this file before any design or CSS change.

---

## 1. Non-negotiables (never break these)

1. **Crisis wording is frozen.** Do not change any number, link, wording or "last verified" date for Tele-MANAS (14416), Emergency (112), official source links (dghs.mohfw.gov.in, mha.gov.in, telemanas.mohfw.gov.in), or the postpartum psychosis guidance. Restyle only — never rephrase.

2. **No clinical features.** No scores, no diagnoses, no gamification, no streaks, no urgency language ("You must act now"), no autoplay media, no tracking pixels, no dark patterns (fake countdowns, forced subscriptions, deceptive defaults).

3. **Kiran is a fictional light mascot.** Never describe it as a chatbot, an AI, a person, or anything that remembers users. It is a visual/brand motif only.

4. **Disclaimer stays in footer.** The sentence "AARAMORA is not therapy, diagnosis or emergency response" (or the full prototype disclaimer) must remain visible on every page footer.

5. **WCAG 2.2 AA minimum.** Text contrast ≥4.5:1; large text and UI ≥3:1; focus rings visible (3px solid `--focus`); touch targets ≥44px; semantic landmarks (`<header>`, `<main>`, `<nav>`, `<footer>`); skip link present and functional; `prefers-reduced-motion` honoured.

6. **Performance budget.** Mobile-first. LCP < 2.5 s on slow 4G (India-realistic). WebP/AVIF images with width/height set, `loading="lazy"`. No heavy JS libraries (no jQuery, no React, no bundlers). Video loads only on press play (`preload="none"`).
7. **Standalone Yoga & Breath page.** `yoga-and-breath.html` remains free of remote runtime assets, including remote font hosts. It uses its local/system font stack. Shared pages may use the design-system web fonts described in REQ-02.

7. **Hindi/Marathi not published.** Devanagari-safe fonts and `line-height: 1.75` prepared. Translations must not appear in production until native-speaker review is complete and signed off.

---

## 2. Design system

### 2.1 Colour tokens (see `tokens.css`)

| Token | Day | Tonight |
|---|---|---|
| `--paper` | `#F6F1E7` | `#1B2923` |
| `--parchment` | `#F1E6D3` | `#182420` |
| `--soft-white` | `#FFFCF7` | `#27372F` |
| `--surface` | `#FFFEFA` | `#27372F` |
| `--ink` | `#2E2A26` | `#F6F0E1` |
| `--ink-secondary` | `#52645A` | `#D6D0C2` |
| `--muted` | `#607067` | `#A8B8AE` |
| `--forest` | `#3F6B63` | `#4E9A7A` |
| `--turmeric` | `#D7A12C` | `#F0B84D` |
| `--terracotta` | `#D98F6B` | `#E8A07A` |
| `--lavender` | `#B9AACB` | `#B9AACB` |
| `--line` | `#D8DFD4` | `#48564C` |
| `--focus` | `#17608C` | `#6BB8E0` |

Mood: soft, warm, quiet, human — "a sunlit reading corner". Not clinical, not corporate, not neon.

Safety colours: help buttons use deep teal (`--forest`) or terracotta (`--terracotta`) with white text. Emergency (112) labels may use a calm coral. Never alarming red except the 112 emergency labels where culturally expected.

### 2.2 Typography

- **Headings:** Fraunces (variable optical-size serif), fallback Georgia, Times New Roman, serif
- **Body:** Inter, fallback Source Sans 3, Arial, Noto Sans, Noto Sans Devanagari, system-ui, sans-serif
- Body: 17px / line-height 1.65; Devanagari text: line-height 1.75
- Max line length for reading blocks: 68ch
- Heading sizes: use `clamp()` fluid scale
- `font-display: swap` on all loaded fonts

### 2.3 Shape and space

- Border radius: 12px (small), 20px (default), 28px (large), 999px (pill)
- Spacing: 8px grid — `--sp-1` (8px) through `--sp-10` (80px)
- Large vertical breathing room between sections (minimum 48px padding)
- Generous card padding (17–24px)

### 2.4 Shadow

- `--shadow-sm`: subtle lift for small elements
- `--shadow`: standard card shadow
- `--shadow-lg`: modal/panel depth
- `--shadow-card-hover`: applied on `:hover` and `:focus-visible` for cards

### 2.5 Motion

- Easing: `cubic-bezier(0.22, 1, 0.36, 1)` (ease-out)
- Durations: 150ms (fast micro), 240ms (standard), 380ms (slow/entrance)
- Scroll animations: gentle fade-rise, 200–400ms
- Kiran glow: soft pulse, slow
- **All animation/transition disabled under `prefers-reduced-motion: reduce`**

### 2.6 Tonight mode

- Base: deep warm navy/umber `#1B2923`
- Reduced blue light — warm greens and amber instead of cool blue
- Same contrast rules apply — do not lower contrast in tonight mode
- Preference stored in `localStorage` key `aaramora-theme`
- Restored before first paint via inline `<script>` in `<head>`

---

## 3. Art direction

One consistent illustration or photography style across the site:
- **Preferred:** soft grainy illustration (botanical, warm-toned) OR warm natural-light photography
- **Never mix** illustration and photography styles on the same page
- **Subject matter:** Indian home window light, chai, notebooks, hands, plants, books, lamps, morning light
- **Faces:** diverse Indian faces shown with dignity, never in distress, never stock-photo smiles
- **Avoid:** brain icons, sad-person-on-bench clichés, corporate wellness stock photos
- **Warli/Madhubani references:** subtle, respectful line art only — not stereotyped, not decorative exoticisation
- All images: original illustrations, AI-generated art we own, or Unsplash/Pexels with proper attribution on Trust page
- All images: `alt` text, `width`/`height` set, `loading="lazy"` (except LCP image above fold)

---

## 4. UX principles

1. **Calm navigation.** 4 visible nav items. Complexity lives behind "More", not in a cluttered header.
2. **Help is always one tap away.** Persistent help pill on every page, prominent on mobile.
3. **Quick exit is non-negotiable.** Visible, fast, uses `location.replace()` so the page is not in browser history.
4. **Never lost.** Breadcrumbs on deep pages. "Back to calm" link at top of main on deep pages.
5. **Honest labels.** Unreviewed content (Women's health, Research) carries a visible "In review" badge.
6. **Language-ready.** Layout supports Devanagari. Switcher placeholder visible but non-functional content labelled "Coming after review".
7. **Source-transparent.** Directory listings show "last checked" date prominently above results.
8. **No dark patterns.** No fake urgency, no guilt trips, no opt-out dark. Feedback links clearly state they go to the site team, not a helpline.
