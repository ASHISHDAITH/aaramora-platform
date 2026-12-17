# AARAMORA Design System

**Version:** 1.0  
**Status:** Repository design source of truth  
**Product:** AARAMORA  
**Product role:** Mental-health information, self-guided reflection and help navigation. It is not therapy, diagnosis, a crisis service, an AI companion or a substitute for a qualified professional.  
**Implementation:** Static HTML, shared CSS and first-party JavaScript. Keep the existing architecture.

> **Design principle — a little light along the way.** AARAMORA should feel calm, editorial, human and trustworthy without looking clinical, childish, over-decorated or like a generic wellness SaaS dashboard. Every page should help a visitor understand where they are, what is available, what is not available, and how to leave or reach human support.

---

## 1. Visual identity

AARAMORA has two complementary visual registers. They are not competing themes and should not be applied at equal intensity on every screen.

### Sandhya Editorial — the base identity

Use this as the default for reading, health education, relationships, privacy, research, reflection and directory content.

- Warm paper canvas, forest-green headings, quiet sage surfaces and restrained turmeric highlights.
- Georgia/serif editorial headlines paired with a system-first sans-serif body stack.
- Measured whitespace, readable line lengths, fine borders, soft corners and low-elevation surfaces.
- Botanical, bookish, human-scale photography. Use real, licensed, context-matched photographs for every visual subject, including abstract concepts. Do not use SVG, vector illustrations, AI-generated images or synthetic artwork.
- Clear content hierarchy rather than decorative density.

### Signal Editorial — the feature register

Use sparingly for a hero feature, a focused process, a highlighted research/tool panel, a page-specific visual panel or a compact data-oriented explanation.

- Deep blue/forest surfaces, emerald and cyan highlights, concise labels, numbered cards and strong internal contrast.
- It must sit inside the Sandhya page structure. It must not turn every section into a dark dashboard.
- Never use Signal emerald to label a person's mental-health state or to imply clinical improvement.
- No streaks, scores, likes, rankings, social-feed conventions, engagement loops or gamified recovery.

### What AARAMORA is not

Do not copy Headspace's proprietary wordmark, character, font, orange/yellow identity or illustration style. Do not reproduce Pinterest pins, Awwwards sites, bookstore brand assets or another organisation's component library. Learn from layout decisions; retain AARAMORA's visual identity and content boundaries.

---

## 2. Colour tokens

The current repository stylesheet is the implementation authority. Keep these CSS values in sync with this document.

| Token | CSS variable | Value | Use |
|---|---|---:|---|
| Paper | `--paper` | `#F6F1E7` | Main page canvas |
| Surface | `--surface` | `#FFFEFA` | Cards, forms and reading panels |
| Ink | `--ink` | `#253A30` | Primary text |
| Muted | `--muted` | `#536157` | Supporting text |
| Forest | `--forest` | `#25483A` | Primary actions and key anchors |
| Sage | `--sage` | `#E4EADF` | Gentle secondary surfaces |
| Line | `--line` | `#D8DFD4` | Borders and dividers |
| Turmeric | `--turmeric` | `#D7A12C` | Small decorative light / accent |
| Amber | `--amber` | `#F0D9A6` | Warm highlight surfaces |
| Rust | `--rust` | `#865047` | Carefully scoped warning / clay accents |
| Focus | `--focus` | `#17608C` | Visible keyboard focus |

### Signal palette

| Token | Value | Use |
|---|---:|---|
| Signal ink | `#0B1B24` | Deep feature surface |
| Signal navy | `#0D2B3E` | Primary Signal surface |
| Signal blue | `#16445B` | Secondary depth |
| Signal emerald | `#39C98D` | Interactive/positive accent |
| Signal mint | `#81E5B6` | Text and small highlights on dark surfaces |
| Signal cyan | `#59C8E9` | Secondary highlight |
| Signal line | `rgba(71,154,155,.24)` | Quiet outline on dark panels |

### Tonight mode

- Keep the existing page-scoped `data-theme="tonight"` behaviour and its local overrides.
- Use deep forest/green surfaces, light warm text and visible borders.
- Do not simply invert every image or replace all colours with pure black/white.
- Check every new visual panel, warning, footnote, form, card and link in both modes.

### Colour rules

- Normal text must meet WCAG 2.2 AA contrast (4.5:1); large text and relevant non-text components require at least 3:1.
- Do not use colour alone to communicate a status, category, danger or action.
- Green/yellow/red are reserved for the Relationship Corner's explicitly described flag education, not a site-wide classification system.
- Gold is a small highlight, never a large block of body text or a warning substitute.

---

## 3. Typography

### Production typography

- **Display / editorial:** `Georgia, serif` with system serif fallbacks.
- **Body / controls:** `Arial, "Noto Sans", system-ui, sans-serif`.
- **Indic fallback:** preserve explicit Devanagari and other script fallback where Hindi/Marathi content is rendered.
- Avoid remote-font dependencies for critical information.
- Do not load proprietary typefaces from another brand.

### Scale

| Role | Desktop guidance | Mobile guidance | Notes |
|---|---:|---:|---|
| Hero H1 | clamp(2.55rem, 5vw, 4.45rem) | clamp to viewport | Short, expressive, 1–3 lines |
| Page H1 | clamp(2.35rem, 4.4vw, 3.65rem) | 2.1–2.6rem | One H1 per page |
| Section H2 | 1.9–2.65rem | 1.7–2.2rem | Editorial serif |
| Card H3 | 1.15–1.5rem | 1.1–1.35rem | Clear, compact |
| Body | 16–18px | 16–18px | line-height 1.6–1.75 |
| Metadata | 12–14px | 12–14px | Must still meet contrast |
| Eyebrow / label | 11–12px | 11–12px | Uppercase sparingly, spaced |

### Text measure

- Body copy: approximately 60–75 characters per line.
- Lead text: up to roughly 70ch.
- Legal, crisis, safeguarding and privacy explanations: use shorter paragraphs, descriptive subheadings and visible source links.
- Do not set important content as image text.

---

## 4. Layout and spacing

- Maximum reading/container width: **1120px**.
- Page gutter: at least 18px on narrow screens; expand to 28–40px where available.
- Use a consistent spacing rhythm: **4, 8, 12, 16, 24, 32, 48, 64, 80px**.
- Main section rhythm: 40–64px vertical spacing; long-form editorial sections can use 64–80px on wide screens.
- Standard cards: 16–22px internal padding, 16–22px radius, thin border, low shadow.
- Feature/visual panels: 20–28px padding and 20–26px radius.
- Avoid repetitive equal-height card grids for every section. Mix a lead visual, a clear content section, a focused card grid and a full-width feature/quote panel where the information warrants it.
- Keep section widths aligned. Use a full-width background only when it has a clear information purpose.
- The sticky header and support strip must not obscure headings or keyboard focus.

### Responsive behaviour

- Desktop: use two-column editorial heroes and 3-column cards only where content can sustain them.
- Tablet: collapse complex feature layouts to 2 columns.
- Mobile: use one-column reading flow; cards stack; images retain useful focal areas and sensible aspect ratios.
- Do not make mobile pages feel like shrunk desktop dashboards.
- Test at 320px, 375px, 768px, 1024px and 1440px, plus 200% text zoom and 400% browser zoom where practical.
- Keep text, controls and actions in DOM order. No essential hover-only content.

---

## 5. Page anatomy

Every public page and utility page must have:

1. One descriptive page title and exactly one H1.
2. The shared support ribbon with verified, direct `tel:` links.
3. The site header, current navigation state, Quick Exit and a working menu on small screens.
4. A short intro explaining the purpose and any meaningful limitation.
5. At least one meaningful visual anchor: a relevant real photograph, a real first-party media poster, or a source-matched collection image. A decorative icon alone does not count.
6. A clear content hierarchy with section headings and generous spacing.
7. A next-step route and a way to return or seek human support.
8. The shared footer, review status where relevant, and a real main landmark for the skip link.

No page should be a blank canvas, a wall of unbroken paragraphs, or an unlabelled stack of cards. Do not add a visual just to satisfy the image count: each visual must help explain the page.

### Route-to-visual map

| Page | Primary visual | Visual purpose |
|---|---|---|
| Home | Credited candid photography + brand-film poster | Help visitors recognise the next route |
| About | AARAMORA brand-film still / book still-life | Show the project's own visual story |
| Get Help | Credited photograph of a supportive conversation | Orient a visitor to support routes without implying an AARAMORA service |
| Access Map | Real Pune streetscape photograph | Give geographic context; never substitute for verified service listings or directions |
| Check-ins | Credited journaling photograph | Signal optional reflection |
| Community | Credited group-conversation photograph | Clearly label the future concept; not an active community |
| Gentle Activities | Credited plant-care photograph | Optional low-pressure visual cue |
| Offline / 404 | Credited supportive-conversation photograph | Make the return/help route visible |
| Privacy | Real desk / reading-space photograph | Explain privacy limits, not a security guarantee |
| Relationship Corner | Existing credited people photography and page-specific visuals | Keep lived experience contextual and respectful |
| Relationship Glossary | Credited conversation photograph | Describe concepts, not people |
| Relationship Reflections | Credited journaling photograph | Reinforce private, unscored reflection |
| Research | Real reading / research-space photograph | Reinforce sources, samples and limits |
| Tools | Real notebook and desk photograph | Explain user-controlled worksheets |
| Trust | Real records / reading-desk photograph | Show review status and responsibility |
| Wellbeing | Credited outdoor or calm-interior photograph | Explain at the visitor's pace |
| Women's Health | Credited woman-in-natural-light photograph | Body awareness, not a medical claim |
| Yoga and Breath | Credited meditation photograph | Optional practice cue |
| Reading Library | Authentic source-matched covers / title pages / folios | Book discovery and provenance |
| Faith and Wisdom | Verified source-matched title pages and folios | Tradition-aware discovery |

---

## 6. Photography-only image system

### Selection rules

1. Use an image only if it helps visitors understand the subject, recognise a real service context, or find the next step.
2. Use authentic, licensed photography for real people, environments and human connection. Never imply a stock/model photograph depicts AARAMORA staff, users, clinicians or service providers.
3. Use real contextual photography of relevant objects, places and everyday environments for abstract concepts such as privacy, research, support pathways, community concepts and personal reflection. Do not draw or generate an illustration.
4. Use official/source-matched artwork for book covers, title pages and manuscript folios. Never generate a fictional cover for a real title or edition.
5. For directories, maps and service pages, photographs must be clearly labelled as contextual imagery and must never be presented as geographic proof or evidence that a service is operating.
6. No image should imply that a service exists, is open, is staffed or is endorsed unless the source verifies it.
7. No unlicensed images, scraped website imagery, Pinterest pins, brand logos or another company's illustrations may be copied into production.

### Technical standards

- Host licensed core photographs locally in `/assets/` where feasible; externally hosted Pexels photos must retain the photographer and source links.
- Use real photographs in JPEG, WebP or AVIF formats. Never use SVG, inline vector artwork, generated illustrations or synthetic cover images in the public website.
- Every informative image has descriptive alt text. Decorative images use empty alt only when the adjacent copy carries the meaning.
- Supply intrinsic `width` and `height`; set `aspect-ratio`, `object-fit` and a deliberate `object-position`.
- Use `loading="lazy"` for below-the-fold assets; do not lazy-load the primary LCP image.
- Use `decoding="async"` and preserve useful placeholders/background colours.
- Keep source/creator/rights/provenance in `docs/IMAGE_CREDITS.md`.
- Precache only small, first-party photographs required for the offline experience. The service-worker cache version must change whenever its precache list changes.
- Validate local file existence, alt text, width/height and video poster existence in CI.

### Never

- Use the same generic image on every page.
- Use a smiling stock face beside crisis or coercion information.
- Use a real-looking map or building illustration that implies a verified location.
- Use AI-generated "book covers" for actual copyrighted works.
- Use a decorative image as the only way to convey emergency information.
- Add autoplay, background video, parallax, flashing, automatic audio or mandatory animation.

---

## 7. Core components

### Navigation and support

- Keep the support ribbon above the navigation and present on every page and 404/offline utility.
- Tele-MANAS and Emergency 112 links must remain directly actionable and accurately described.
- Quick Exit remains visible; explain that it does not clear browser history, logs or network records.
- Mobile menu must expose an explicit `aria-expanded` state and retain all navigation destinations.

### Buttons and links

- One dominant primary action per section.
- Primary button: forest fill, light label, high contrast, clear focus ring.
- Secondary button: warm surface, ink label, line border.
- Use links for navigation and buttons for actions.
- Do not style every inline link as a pill.

### Cards

- Use cards for grouped information, not as the default wrapper for every paragraph.
- Include a clear title, short description and a natural action only when appropriate.
- Don't force all card descriptions to equal length or all panels to the same height.
- Metadata must remain readable and not be used as low-contrast decoration.

### Visual feature panel

- Two-column layout on wide viewports: explanatory text + contextual photograph.
- Stack on mobile, preserving reading order.
- Warm page sections and Signal panels may alternate, but the whole page should not become a continuous dark panel.
- Photo frames use one consistent radius and deliberate crop. Avoid random border radii.

### Forms and tools

- Label every field and explain if optional.
- Use clear "Clear" and reset affordances only when they work.
- Keep the privacy statement next to the tool, not hidden in the footer.
- Never score or rank a visitor, partner, mood or relationship.
- No journal, crisis input, reflection or private answer is sent to a server or inference service in v1.

---

## 8. Accessibility, privacy and content safety

- WCAG 2.2 AA is the baseline.
- Semantic HTML first; ARIA only when the native element needs it.
- One H1; sequential headings; labelled landmarks; valid skip link; keyboard-visible focus.
- Support keyboard-only, screen reader, zoom, reduced motion, high contrast and 320px width.
- Minimum practical touch target: 44×44px wherever possible.
- Respect `prefers-reduced-motion`; no motion is required to understand content.
- Keep Hindi/Marathi content and scripts readable with appropriate font fallbacks and line-height.
- Do not imply confidentiality beyond what hosting and browser behaviour support.
- Never remove or visually demote crisis pathways for aesthetic reasons.
- The site is informational and navigational, not therapy, diagnosis, emergency response or a replacement for professional care.
- Relationship flags are educational prompts, not a diagnostic instrument or a stay/leave recommendation.
- Draft sections remain visibly marked as draft/noindex until appropriate clinical, safeguarding and language review is complete.

---

## 9. Reference research and inspiration

The following references inform principles, not assets or brand copying.

### Design system method

- [VoltAgent / Awesome DESIGN.md](https://github.com/VoltAgent/awesome-design-md) — plain-text design-system documentation that records hierarchy, tokens, patterns and rules for design agents. This repository's MIT-licensed format influenced this file; no third-party brand DESIGN.md was copied wholesale.

### Accessibility and information design

- [NHS Every Mind Matters accessibility statement](https://www.nhs.uk/every-mind-matters/accessibility/) — keyboard access, zoom up to 400%, colour/contrast/font customisation and plain language. Use these as test expectations, not as proof that AARAMORA already meets them.
- [NHS Service Manual design principles](https://service-manual.nhs.uk/design-system/design-principles) — clear task-focused structure and consistent patterns.

### Wellness illustration and photography

- [Headspace brand identity case study](https://www.feats.co/project/headspace-brand-identity) — example of a coherent system combining illustration, photography, typography and multiple touchpoints. AARAMORA must not copy Headspace's character, typeface, proprietary assets or orange/yellow brand palette.
- [Headspace website design analysis](https://design-quest.park-labs.com/en/inspiration/headspace) — reference for separating illustration and photography into consistent rounded cards; use only as a layout observation.

### Visual discovery

- Pinterest, Awwwards and Behance can be used as moodboard/discovery sources for editorial layout, art direction, image crops and card rhythm. These are not code sources, licensing sources or evidence of accessibility. Do not import a pin, screenshot, template or image to production without verifying original authorship and reuse rights.
- [Pinterest: editorial wellness website design search](https://www.pinterest.com/search/pins/?q=editorial%20wellness%20website%20design)
- [Awwwards](https://www.awwwards.com/) — use for composition and hierarchy inspiration only, not as a substitute for user testing or accessibility validation.
- [Behance](https://www.behance.net/) — use for moodboard research and art-direction comparison only.

### AARAMORA's own decisions

- Retain the established warm paper / forest / sage / turmeric identity as the default.
- Use real, licensed, context-matched photographs for privacy, help routing, research, tools and abstract concepts.
- Use verified, licensed photographs and source-matched book imagery where those are materially more accurate.
- Maintain a distinct Signal Editorial treatment for feature panels, not as an all-page theme.
- Keep the page task and safety message more prominent than decoration.

---

## 10. Design QA and release gate

Before a new page or major redesign is merged, verify:

- [ ] One H1, meaningful title, skip link, main landmark and working navigation.
- [ ] A meaningful first-party visual or approved source-matched image appears on the page.
- [ ] Every image has appropriate alt text and intrinsic dimensions.
- [ ] All referenced local assets exist and load in a clean browser session.
- [ ] Desktop, tablet, 375px mobile and 320px mobile reviewed.
- [ ] 200% text and 400% browser zoom reflow checked.
- [ ] Tonight mode checked for cards, forms, notices and image panels.
- [ ] Keyboard and visible focus checked around sticky header and all controls.
- [ ] Reduced-motion setting checked.
- [ ] 4.5:1 normal text contrast and 3:1 large text/non-text contrast checked.
- [ ] Crisis routes, privacy boundary, draft notices and noindex status preserved.
- [ ] No external trackers, remote font dependencies, autoplay or private-data transmission added.
- [ ] Service worker version and precache list updated when assets change.
- [ ] Public-site checker and relevant Python/Node tests pass.
- [ ] Preview manually reviewed; only then submit for merge.

**A page is not complete because it looks attractive. It is complete when the visitor can understand it, use it, leave it, and reach the right human support without confusion.**


## 11. Editable Figma foundations

**Figma file:** [AARAMORA — Visual Design System](https://www.figma.com/design/3J9MXZSUUZ5cRYAvanGaJE/AARAMORA-Visual-Design-System?node-id=5-75)

The `00 Foundations` page contains:
- 22 colour variables across Sandhya, Signal and Tonight reference colours.
- 10 layout variables covering spacing, corner radius and content width.
- Four editable text styles for display, section heading, body and label.
- Colour swatches, typography specimens, one reusable feature-panel example and page/accessibility rules.

The Figma serif specimen uses Cormorant Garamond because that family is available in the connected Figma workspace. Production CSS continues to use Georgia/system serif; the Figma specimen is a visual exploration, not a licence or an instruction to change the production font without a separate type review.

The connected Canva account did not contain an AARAMORA Brand Kit or saved AARAMORA designs at the time of review. No third-party Canva template, logo or brand asset was imported. No Pinterest connector was available; Pinterest was used only as a visual-discovery reference, not as a source of production image assets.


## 12. Sitewide implementation contract

This specification is implemented through the shared `/site.css` stylesheet on all 21 public/content/utility routes. The 22nd HTML document at `research/visual-report.html` is an internal concept report: it imports `/site.css` and is marked `noindex,nofollow`.

- Shared root tokens are the source of truth. Page-specific styles may add semantic accents, but their base paper, ink, forest, sage, line, focus and container width must resolve to the values in Section 2.
- `assets/css/reading-library.css` and `assets/css/relationship-visual-refresh.css` preserve their distinct editorial compositions while mapping local base variables to the sitewide token values.
- Heading hierarchy, body measure, layout gutters, card radii, control sizing, active navigation state, Tonight mode, reduced motion and section scroll offsets are enforced at the shared layer.
- Sandhya Editorial is the default page language. Signal Editorial is a selective dark feature treatment only; it must not be applied to every hero or every section.
- Every public route keeps its contextual visual, support ribbon, Quick Exit, skip link, one H1 and privacy/safeguarding boundaries. The catalogue pages retain exact-edition provenance and must never use generated substitute covers.
- CI tests token parity, route visuals, local image existence, current navigation state, service-worker cache contents, noindex status for the internal report, and reduced-motion/Tonight support.


## Phase 1 contrast and responsive implementation note · 16 December 2026

The Reading Library uses a Signal-gradient hero inside the Sandhya editorial page. Its foreground colours must be checked against the full gradient, not a single midpoint. Use warm ivory `#F6F0E1` for primary text, muted parchment `#D7D0BE` for supporting text, and light clay `#F0B39A` for the emphasized headline phrase. The review-status note is a separate light parchment panel with dark ink text, including in Tonight mode. Keep these overrides page-scoped so they do not recolour other Signal panels or the Faith and Wisdom page.


## Shared page shell and progressive disclosure · 16 December 2026

- Public pages share one support-first header pattern: support ribbon, six-link nav, an in-header Tonight Mode toggle, Quick Exit, skip link and footer. The 404 and offline utility pages keep the same support and navigation access.
- Keep the support ribbon dates aligned to data/service-links.json; the date describes an official source check, not clinical approval.
- Long pages use contextual jump indexes rather than sticky overlays that cover text. On the Relationships page, safety remains before the index and all relationship-safety material.
- Wellbeing guide search is local to the page and filters the ten existing native disclosure guides. Without JavaScript, every native disclosure remains reachable. Search does not persist, transmit or create a diagnostic label.
- Reading Library catalogue pagination is progressive rendering only. Filters and search still operate over all 49 original metadata records; the initial visible subset does not delete or rewrite catalogue entries.
- Keep duplicate visual assets out of the public build when their identical canonical source is already present. Preserve the original master and vertical film exports, their hashes and provenance manifest.
- New shared release components live in assets/css/sitewide-release.css; site.css remains the foundation for shared tokens and existing site-wide layout. Page-specific stylesheets continue to own specialist compositions.


## Production photo-only rule · 17 December 2026

This is a strict production requirement, not a visual preference:

- No SVG files, inline SVG markup, SVG sprites, SVG data URIs, vector illustrations or SVG favicon may be added to the repository or deployed website.
- No AI-generated or synthetic photographs may be used as if they were documentary photography. Use real, licensed photographs with photographer/source provenance.
- For named books, use the exact publisher cover, official edition title page or historical source scan. If no authentic image is available, use a real contextual photograph and label it as contextual imagery, not as the book cover.
- Do not scrape competitor sites, Pinterest or other websites for images. Source photographs from providers whose licence permits the intended use, retain visible credits and avoid implying endorsement.
- Use typographic brand marks and native HTML/CSS for controls. Do not replace removed SVGs with emoji, CSS drawings or text-based illustrations.
- Build and CI must fail if any SVG file or SVG reference appears in public output.

The current public site uses real Pexels photography for its homepage pause cards, source-matched publication imagery in the Library and the first-party reading-room photograph for the PWA icon. This rule supersedes earlier vector and illustration guidance in this file.
