# Design — AARAMORA Visual Refresh

---

## 1. Token map (tokens.css)

### Day mode (:root)

```css
/* Backgrounds */
--cream:          #F8F1E5
--parchment:      #F1E6D3
--soft-white:     #FFFCF7
--paper:          #F6F1E7   /* primary page background */
--surface:        #FFFEFA   /* card surface */

/* Text */
--ink:            #2E2A26   /* body text — warm charcoal, not pure black */
--ink-secondary:  #52645A
--muted:          #607067

/* Brand */
--forest:         #3F6B63   /* primary action, links */
--sage:           #E4EADF
--sage-mid:       #C8D9CC
--turmeric:       #D7A12C   /* Kiran glow, accent highlight */
--amber:          #F0D9A6
--terracotta:     #D98F6B   /* help pill, secondary actions */
--lavender:       #B9AACB   /* tertiary accent */
--rust:           #865047

/* UI */
--line:           #D8DFD4
--focus:          #17608C
--focus-ring:     3px solid var(--focus)

/* Typography */
--font-serif:     'Fraunces', Georgia, 'Times New Roman', serif
--font-sans:      'Inter', 'Source Sans 3', Arial, 'Noto Sans', 'Noto Sans Devanagari', system-ui, sans-serif
--font-size-base: 17px
--line-height-base: 1.65
--line-height-devanagari: 1.75
--measure:        68ch

/* Spacing (8px grid) */
--sp-1:  8px
--sp-2:  16px
--sp-3:  24px
--sp-4:  32px
--sp-5:  40px
--sp-6:  48px
--sp-8:  64px
--sp-10: 80px

/* Shape */
--radius-sm:   12px
--radius:      20px
--radius-lg:   28px
--radius-pill: 999px

/* Shadow */
--shadow-sm:         0 2px 8px rgba(46,42,38,.07)
--shadow:            0 6px 20px rgba(46,42,38,.09)
--shadow-lg:         0 12px 36px rgba(46,42,38,.12)
--shadow-card-hover: 0 16px 40px rgba(46,42,38,.15)

/* Motion */
--ease-out:      cubic-bezier(0.22, 1, 0.36, 1)
--duration-fast: 150ms
--duration:      240ms
--duration-slow: 380ms
```

### Tonight mode (body[data-theme="tonight"])

```css
--paper:         #1B2923
--parchment:     #182420
--soft-white:    #27372F
--surface:       #27372F
--ink:           #F6F0E1
--ink-secondary: #D6D0C2
--muted:         #A8B8AE
--forest:        #4E9A7A
--line:          #48564C
--turmeric:      #F0B84D
--terracotta:    #E8A07A
--focus:         #6BB8E0
```

### prefers-reduced-motion

```css
--duration-fast: 0ms
--duration:      0ms
--duration-slow: 0ms
```

---

## 2. Typography scale

| Use | Rule | Value |
|---|---|---|
| Hero heading | `h1`, `.page-title` | `clamp(2.55rem, 5vw, 4.45rem) / 1.04` Fraunces 500 |
| Section heading | `.section-title`, `h2` | `clamp(1.9rem, 3.4vw, 2.65rem) / 1.16` Fraunces 500 |
| Card heading | `h3` in cards | `1.2–1.45rem / 1.25` Fraunces 500 |
| Body | `body`, `p` | `17px / 1.65` Inter 400 |
| Small / muted | `.muted`, `small` | `0.86rem / 1.5` Inter 400 |
| Eyebrow / kicker | `.eyebrow` | `0.74rem / 1` Inter 850, uppercase, letter-spacing 0.15em |
| Button | `.button` | `inherit` Inter 800 |
| Support number | `.support-number` | `1.8rem / 1` Georgia/Fraunces 750 |

---

## 3. Component anatomy

### 3.1 Site header

```
<header class="site-header">          position:sticky top:0 z-index:100
  <div class="wrap header-inner">     flex row, align-items:center, gap clamp
    <a class="brand">                 logo + wordmark, flex:0 0 auto
    <button class="menu-toggle">      mobile only (display:none ≥820px)
    <nav class="main-nav" id="site-nav">  4 items + "More" details/summary
      <a>Get help now</a>
      <a>Understand</a>
      <a>Tools</a>
      <details class="nav-more">
        <summary>More ▾</summary>
        <div class="nav-more-panel">  8 secondary links
    <select class="lang-switcher">    EN active, HI/MR disabled
    <a class="help-pill">             desktop: static inline; mobile: fixed
    <a class="quick-exit">
```

### 3.2 "More" panel

- Desktop: `<details>` inside nav. `summary` styled as a nav pill. Panel is `position:absolute` dropdown, min-width 220px, `--shadow-lg`, `--radius-lg`, white/surface background.
- Mobile: appears as extra items in the existing grid menu (no `<details>`, flat list separated by a visual divider).
- Keyboard: Escape closes. Focus returns to summary.

### 3.3 Help pill

```
<a class="help-pill" href="get-help.html" aria-label="Get help now">
  🤝 Get help
</a>
```

- Mobile: `position:fixed; bottom:76px; right:20px` (above tonight toggle at 22px)
- Desktop: static, inline after nav
- Background: `--terracotta` (#D98F6B); colour: white
- Min-height: 44px; border-radius: `--radius-pill`
- Hidden on `.page-get-help` body

### 3.4 Hero (index.html)

```
<section class="hero">
  <div class="wrap hero-grid">         grid 55% / 45% ≥768px
    <div class="hero-copy-block">
      <div class="eyebrow">
      <h1>
      <p class="hero-copy">
      <div class="hero-actions">       flex row, gap 12px
        <a class="button hero-primary">   Explore the guides →
        <a class="button secondary">      Find human support
      <span class="kiran-glow">         floating Kiran motif
    <figure class="hero-film">
      <div class="hero-film-frame">    aspect-ratio wrapper
        <video controls preload="none">
      <svg class="hero-gradient-wash" aria-hidden="true">  radial gradient
```

### 3.5 Section divider

```html
<div class="section-divider" aria-hidden="true">
  <svg viewBox="0 0 1440 48" preserveAspectRatio="none" ...>
    <path d="M0,0 C360,48 1080,48 1440,0 L1440,48 L0,48 Z" fill="var(--parchment)"/>
  </svg>
</div>
```

CSS: `width:100%; display:block; line-height:0; margin:0;`

### 3.6 Pathway card (tinted variants)

```css
.tint-sage    { background: #EDF2EB; }
.tint-apricot { background: #FAF0E8; }
.tint-lavender{ background: #F4F0F8; }
```

### 3.7 Trust badge

```html
<div class="trust-badges">
  <span class="trust-badge">
    <svg aria-hidden="true"><!-- checkmark icon --></svg>
    Evidence-aware
  </span>
  ...
</div>
```

### 3.8 Footer

```
<footer class="site-footer">
  <div class="footer-wave" aria-hidden="true"><svg .../></div>
  <div class="wrap">
    <div class="footer-cols">          grid 4 columns ≥768px, 2 on tablet, 1 on mobile
      <div class="footer-col">Help links
      <div class="footer-col">Explore links
      <div class="footer-col">About links
      <div class="footer-col">Legal/feedback
    <p class="footer-note">           disclaimer — unchanged
```

---

## 4. Motion spec

| Interaction | Property | Duration | Easing |
|---|---|---|---|
| Card hover lift | transform + box-shadow | 240ms | ease-out |
| Nav link hover | background-color, border-color | 180ms | ease |
| Tonight toggle | background-color, border-color | 240ms | ease-out |
| Help pill hover | background-color | 200ms | ease-out |
| "More" panel open | opacity + translateY | 200ms | ease-out |
| QE tooltip | opacity + translateY | 240ms | ease-out |
| Kiran glow pulse | text-shadow | 2000ms | ease-in-out, alternate, infinite |

All transitions off under `prefers-reduced-motion: reduce`.

---

## 5. Responsive breakpoints

| Width | Layout changes |
|---|---|
| 360px | Single column. Nav hidden behind hamburger. Help pill bottom-right fixed. Cards full width. |
| 390px | Same as 360. Nav items full width in grid. |
| 768px | Two columns for pathway cards, support cards. Hero grid activates (55/45). |
| 1024px | Full desktop nav visible. Footer 4-column. Quick start 4-column. |
| 1440px | Constrained to `max-width: 1120px` wrap. No horizontal overflow. |

---

## 6. Tonight mode — component colour map

| Component | Day background | Tonight background | Day text | Tonight text |
|---|---|---|---|---|
| Page | `--paper` #F6F1E7 | #1B2923 | `--ink` #2E2A26 | #F6F0E1 |
| Cards | `--surface` #FFFEFA | #27372F | `--ink` | #F6F0E1 |
| Support ribbon | #E7ECE2 | #1B2923 | #2E4A3B | #D6D0C2 |
| Header | #F6F1E7 | #1B2923 | — | — |
| Help pill | `--terracotta` #D98F6B | #E8A07A | #fff | #fff |
| Tonight toggle | #25483A | #F6F0E1 | #fff | #1B2923 |
| Trust strip | #25483A | #1B2923 | #F9F5E9 | #EDE8E0 |
| Footer | #EAE9E1 | #182420 | #536359 | #9DBDAE |
