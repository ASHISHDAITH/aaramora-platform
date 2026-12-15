# Relationship Corner design direction

**Name:** Quiet Botanical Editorial  
**Page:** `relationships.html`  
**Status:** Implemented on a feature branch; pending preview review  
**Date:** 16 December 2026

## Design intent

The Relationship Corner should feel like a thoughtful editorial guide, not a clinical portal, dating app, or generic SaaS dashboard. The content already carries serious emotional and safety topics. Visual hierarchy should help a visitor find the right section, pause when needed, and read at a comfortable pace.

AARAMORA's existing warm-paper, deep-ink, forest and sage identity remains the source of truth. Additional mineral blue, clay and soft plum surfaces distinguish different content roles without introducing a new brand palette.

## Reference study

The design review consulted [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md), including its public analyses of [Oura](https://github.com/VoltAgent/awesome-design-md/tree/main/design-md/oura), [Anthropic](https://github.com/VoltAgent/awesome-design-md/tree/main/design-md/anthropic) and [Airbnb](https://github.com/VoltAgent/awesome-design-md/tree/main/design-md/airbnb).

Patterns considered useful:
- Oura: a quiet wellness/editorial voice, restrained earth tones, strong image framing and clear typographic levels.
- Anthropic: considered line length, generous whitespace, measured use of surfaces and low-noise interaction states.
- Airbnb: image hierarchy, consistent card geometry, useful photo captions and clear separation between primary and secondary actions.

These are reference observations, not copied brand systems. AARAMORA does not reuse third-party logos, proprietary fonts, exact components or brand-specific color combinations.

## Semantic palette

The page-scoped variables live in `assets/css/relationship-visual-refresh.css`.

| Token | Value | Role |
|---|---|---|
| `--rc-paper` | `#F6F3EB` | Main warm paper canvas |
| `--rc-cream` | `#FFFEFA` | Reading and content surfaces |
| `--rc-ink` | `#263B32` | Primary text |
| `--rc-ink-soft` | `#506359` | Secondary body text |
| `--rc-forest` | `#24483A` | Primary action and grounding color |
| `--rc-sage` | `#E4ECE2` | Wellbeing, autonomy and reflection surfaces |
| `--rc-blue` | `#E5EEF0` | Communication and information surfaces |
| `--rc-clay` | `#F3E5DD` | Family and emotionally sensitive material |
| `--rc-plum` | `#ECE8F1` | Reflective prompts and conversation scripts |
| `--rc-line` | `#D7DED4` | Quiet borders |
| `--rc-gold` | `#D8B775` | Restrained emphasis only |

Safety meaning continues to come from the existing labelled green/yellow/red system. These colors are not repurposed as decorative status labels.

## Typography

- Keep the established Georgia editorial serif for page and card headings.
- Keep the system sans stack for body copy, labels, controls and captions, including the existing Indic-language fallback.
- Use balanced headings and readable paragraph widths rather than adding decorative display fonts.
- Preserve 16px minimum body sizing, existing content wording and clear heading hierarchy.

## Layout and component language

- Hero: one strong image with a quiet caption, a clear title and a small number of actions.
- Pathway navigation: compact topic tiles with distinct but related surfaces.
- Problem library: a two-column desktop accordion grid, a readable filter panel, and category-colored rails that reinforce the written category label.
- India guide: clay/paper section, a family-conversation photograph, and six content cards whose surfaces distinguish readiness, inter-caste, inter-religious, conversation, safety and law.
- Foundations: two-column editorial accordions with topic navigation and subtle section tinting.
- Flags: the existing dark compass presentation and semantic green/yellow/red meanings remain intact.
- Age stages: three cards with one relevant photograph each; studying/friendship imagery for 14–18, an at-home conversation for 18–24, and family-life imagery for 24+.
- Reading shelf: all 48 sources remain inside one responsive grid, 3 columns on wide screens, 2 on medium screens and 1 on small screens.

## Photography and provenance

All four added photographs are illustrative. They do not depict AARAMORA users, staff, contributors, or representative case studies. Existing image credits are retained.

Added Pexels sources:
- 14–18 study setting: [Antoni Shkraba Studio, students studying together](https://www.pexels.com/photo/students-doing-their-classwork-together-5306450/).
- 18–24 conversation: [Ketut Subiyanto, Indian couple talking over tea](https://www.pexels.com/photo/crop-happy-married-indian-couple-drinking-tea-and-talking-at-home-4307800/).
- 24+ family life: [Tima Miroshnichenko, family in a living room](https://www.pexels.com/photo/a-family-in-a-living-room-5591277/).
- India family guide: [World Sikh Organization of Canada, family conversation](https://www.pexels.com/photo/a-family-having-a-conversation-in-the-living-room-14769681/).

Each image has an explicit width/height, descriptive alt text, lazy loading and a visible creator/source credit. The page CSP allows the exact image host `images.pexels.com`; no additional script host or analytics provider was introduced.

## Interaction, accessibility and responsive behavior

- Existing semantic `details/summary`, links, form controls, safety check, Quick Exit, support routes and navigation are preserved.
- Focus-visible outlines remain present for accordion and interactive controls.
- Key interactive controls retain their minimum touch-height styling.
- Body copy and captions retain readable contrast against their surfaces; status is never communicated by color alone.
- The layout reflows through 1100px, 760px, 680px and 420px breakpoints.
- Tonight Mode is styled independently, rather than relying on light-mode colors to invert correctly.
- Hover elevation is optional and limited to hover-capable pointers. Reduced-motion preferences remove transitions and lift effects.
- No new user input, storage, analytics, autoplay, or page-level JavaScript behavior is added.

## Cache and verification

- New page stylesheet: `/assets/css/relationship-visual-refresh.css`.
- Service-worker cache: `aaramora-support-v18`.
- Regression coverage checks the CSS link, Pexels source/creator links, image alt text, CSP permission, semantic palette, responsive breakpoints, Tonight Mode, reduced motion and the service-worker cache entry.
- Existing content tests continue to verify 17 problem guides, 6 India guide cards, 3 age-stage guides and 48 reading references inside the reading grid.

Automated checks and source inspection do not certify WCAG conformance. Manual review is still required at 1440px, 1024px, 768px, 390px and 320px, with 200%/400% zoom, keyboard-only operation, forced-colors and reduced-motion settings.
