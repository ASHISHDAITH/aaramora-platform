# First-Visit Design System v2

**Product name:** AARAMORA  
**Tagline:** A gentle place to begin again.  
**Audience:** Adults in India, including people arriving under stress, with limited time, low-end Android devices, constrained data, or a preference for English, Hindi, Marathi or Romanised Hindi.  
**Role:** Mental-health information and help navigation. Not therapy, diagnosis, crisis response or an AI companion.

## Design idea

**A little light along the way.** A quiet, editorial garden-path metaphor with one small static light character, provisionally named Kiran. The illustration helps orient visitors; it does not speak, assess them, collect information or signal progress.

## Visual tokens

| Token | Value | Use |
|---|---|---|
| Paper | `#F6F3EB` | Main background |
| Warm surface | `#FFFEFA` | Cards and reading surfaces |
| Forest | `#20483D` | Primary actions / dark support surface |
| Ink | `#203C34` | Main text |
| Muted ink | `#64746A` | Supporting text |
| Sage | `#DFE9DE` | Calm surfaces |
| Pale blue | `#E2EBE9` | Secondary surfaces |
| Lilac | `#E7E1EA` | Occasional accent |
| Clay | `#EBD8CC` | Warm accent |
| Gold | `#DDBA76` | Small decorative highlight only |  
| Border | `#D9E1D8` | Quiet outlines and dividers |  
| Focus | `#1E5E91` | Visible keyboard focus |

Colours are visual design choices, not treatment or calming claims. Check actual component states for WCAG 2.2 AA contrast. Use 4.5:1 minimum for normal text, 3:1 for large text and relevant non-text UI elements.

## AARAMORA homepage visual direction

The homepage uses an editorial, botanical direction rather than a generic wellness dashboard:
- Warm paper background, deep forest-green text and primary actions, restrained sage, pale blue, muted lilac and clay.
- Large serif hero typography paired with a system-first sans-serif body stack.
- Spacious section rhythm, soft 24–32 px radii, thin green-grey borders and low-contrast shadows.
- Photography is used in three optional pathway cards: journaling, supportive conversation and a clinician visit. Each image has useful alt text, lazy loading and a visible creator/source credit. Stock images must never be presented as AARAMORA members, testimonials or actual staff.
- The hero brand film is the 16:9 AARAMORA master, 33.325 seconds, with native controls, `preload=none`, `playsinline`, a poster and no autoplay. A separate link opens the 9:16 social edit.
- On smaller screens the hero stacks; pathway cards collapse into one column. The video remains 16:9 with native controls.

The current Pexels photographs are externally served image files. They contain no tracking SDK, but visitor browsers make requests to the image host; a later privacy/performance pass may self-host optimized licensed copies. Retain source, creator and licence metadata if images are replaced.

## Simple-first homepage update

The homepage uses progressive disclosure so first-time visitors see fewer choices at once:
- Keep five common destinations visible: Explore, Mental wellbeing, Relationships, Women's health and Find support.
- Group Gentle activities, Guides, Check-ins & planners, Reading library and Our promises inside a clearly labelled “More” menu. All destinations remain available; this is a grouping change, not feature removal.
- Keep the support ribbon visible at the top.
- Use one short explanation and two clear actions in the hero. The lower-priority “See how AARAMORA works” link remains available.
- Show the 16:9 AARAMORA brand film in the hero with native controls. Do not autoplay. The 9:16 edit remains available as a separate link.
- Use direct headings and short descriptions on the three image-led pathways: Write it down, Talk to someone and Find professional help.
- On mobile, the navigation is a compact Menu control. The grouped destinations remain accessible inside the expanded menu.
- Preserve all page sections, tools, routes, support links, language choices and quick exit. A layout simplification must not delete functionality.

## Typography

- Body: system-first sans stack with explicit Devanagari fallback (`Noto Sans Devanagari`).
- Editorial headings: restrained Georgia / serif fallback.
- Body size: 16–18 px; line height around 1.6.
- Reading column: approximately 60–75 characters.
- Test 200% text zoom, Hindi/Marathi shaping, conjuncts and line wrapping.
- Do not rely on a remote font service for critical content.

## Layout and components

- Crisis/help strip is present on every page and has working `tel:` links.
- Sticky header with four predictable routes and a compact language selector.
- Mobile menu has explicit expanded/collapsed state.
- One primary CTA per major section; secondary support route always visible.
- 44×44 px practical touch targets where possible.
- No hover-only functions.
- No autoplay, flashing, parallax, ambient audio or mandatory animation.
- Honor `prefers-reduced-motion`.
- Every page has a skip link, meaningful landmarks, focus styles and descriptive labels.
- Keep a blank-page quick exit, but state clearly that it does not erase browser history, logs or shared-device activity.

## Character: Kiran (provisional)

- Small abstract firefly/light, static vector illustration, non-human.
- Optional decorative guide. Ignore it without losing information.
- No chat, memory, notifications, personal questions, moods, streaks, badges or progress states.
- Do not portray a visitor as broken, trapped, frightened or waiting to be rescued.
- Name/symbolism to be reviewed by Hindi/Marathi speakers and lived-experience co-designers.
- The character is not the platform brand.

## Copy rules

Prefer:
- “You can choose what feels useful.”
- “You can skip this.”
- “Here are a few options.”
- “This information may help you decide what to do next.”
- “This page was reviewed by…”
- “The platform cannot provide emergency help. Here are verified services.”

Avoid:
- “We know exactly how you feel.”
- “You are safe here” as an absolute guarantee.
- “Tell us what happened.”
- “Your healing journey starts now.”
- “Fix your mind.”
- “Complete your recovery.”
- Clinical, trauma-relief or diagnosis promises.
- Fake testimonials and fabricated success stories.

## Privacy and safety defaults

- No account gate for core content or help information.
- No server-side personal mental-health data in v1.
- Diaries and tools must remain local-only after code and network review.
- Do not send real user messages, diary entries, quiz answers or crisis inputs to free inference services.
- No analytics SDKs, heatmaps, ad pixels or retargeting on sensitive routes.
- Crisis information must work if AI, databases, third-party APIs or scripts fail.
- All help services need a source, owner, last-verified date and next-review date.


## Women's Health corner

Add a distinct top-level navigation destination: **Women's health**. Use a warm muted-clay / sage secondary surface, but keep the same typography, focus visibility, readable line length and card system. The corner should not use stock imagery or stereotyped pink/feminine iconography.

Content entry points:
- PMOS (formerly PCOS), using both terms for search during the naming transition.
- Endometriosis.
- Heavy / painful periods, fibroids and adenomyosis.
- PMS / PMDD.
- Perimenopause / menopause.
- Thyroid conditions.
- Iron deficiency / anaemia.
- Postpartum depression, anxiety and urgent postpartum psychosis information.

Each topic follows a consistent pattern: what it is, signs to discuss, what may help, when to seek assessment, what is uncertain, named reviewer, sources and review date.

The design must never imply that clicking a card identifies a diagnosis. No fertility claims, hormone-balancing promises, supplement stacks, medication doses, weight-loss messaging or one-size-fits-all diet advice. Use “what may help” rather than “how to cure / fix / balance hormones”.

Include the PMOS and midlife cognition research spotlight with the observational-evidence caveat. The brain-health study cannot be presented as proof of causation, brain damage or future dementia.

## Shared navigation and discovery refinements · 24 November 2026

The shared six-link navigation keeps Relationship Corner and Reading Library directly accessible while retaining Get help now, Understand, Tools and Trust. Its mobile panel is keyboard-operable, exposes expanded state, closes on Escape and outside click, and marks the current destination. The homepage adds two non-destructive discovery cards for relationship learning and reading. Reading Library format chips display live counts across Book, Video, Audiobook, Audio, Article, Blog and Image; counts overlap because a source may have multiple types. Existing reading shelves and the 49-record catalogue remain intact. Menu behavior is centralized in `site.js`; pages with a menu must load that shared controller.


## Homepage implementation alignment · 10 December 2026

The homepage has been brought into line with the simple-first direction above:

- The hero now leads with the promise “You don't have to figure everything out today.”
- Two primary choices are shown: Explore the guides and Find human support. “See how AARAMORA works” remains a quieter text link.
- The 16:9 AARAMORA master film is user-initiated, uses native controls, has a poster image and uses `preload="none"`. It does not autoplay.
- The first pathway row keeps Understand, Try something small and Find a person. Gentle activities and Tonight mode remain available as quieter secondary routes.
- Relationship Corner, Reading Library, the human-support details, Quick exit and Trust Ledger remain on the homepage.
- Homepage-only styling is scoped under `.home-page`; other page templates keep their existing layout. Desktop, tablet, mobile and Tonight mode rules are included.
- No tracking, accounts, third-party media hosts, new frameworks or server-side features were added.


## Homepage relaxation and encouragement photography · 10 December 2026

- Added two original AI-generated illustrative photographs to the homepage: a quiet reading nook for optional rest activities, and a sunrise hillside walk for the Reading Library encouragement route.
- Both cards are optional, image-led pathways below the three main destinations. They do not replace existing navigation, support information, or tools.
- The images are labelled as illustrative and do not depict real AARAMORA users, clinicians, reviewers or service providers.
- The images are optimized WebP files at approximately 1440 × 810 and are lazy-loaded. They are added to the service-worker core cache; the cache version is bumped so returning visitors receive the new assets.
- The relaxation card links to Gentle Activities. The encouragement card links to the existing source-linked Reading Library. Copy avoids promising emotional or clinical outcomes.
- Both cards support desktop, tablet, mobile and Tonight mode. Existing page styles remain unaffected.


## Shared navigation implementation · 10 December 2026

The header now has three direct destinations and a More control. More groups eight secondary destinations: Relationship Corner, Reading Library, Trust, Yoga & Breath, Gentle activities, Research, Community and Access Map. Desktop uses the native details/summary dropdown. On mobile, opening the hamburger menu opens the group as a flat grid separated by a divider; the summary itself is visually hidden at that breakpoint. Active-page indication remains on the matching destination.

Keyboard behaviour: Enter/Space uses native summary behaviour on desktop; Escape closes the dropdown and returns focus to its summary. On mobile, Escape closes the full menu and returns focus to the menu button. Clicking outside the dropdown closes it. The shared controller updates the summary's `aria-expanded` value.


## Homepage hero art direction · 10 December 2026

- At viewport widths of 768px and above, the homepage hero uses an asymmetric 55/45 copy-to-film grid. Below 768px, the copy and film stack.
- A decorative Kiran motif sits near the film artwork. It is marked `aria-hidden` and is not interactive or presented as an assistant.
- A radial SVG wash sits behind the film artwork. It is decorative, uses no external asset, and is hidden from assistive technology.
- Both existing primary actions remain: Explore the guides → `wellbeing.html`; Find human support → `get-help.html`.
- The approved brand film remains native-control, user-initiated and `preload="none"`. No autoplay or remote media is added.
- Day and Tonight mode styles are included; reduced-motion preference is respected.


## Design agent skills

Project-local skill snapshots are available in `.agents/skills/frontend-design/` and `.agents/skills/web-design-guidelines/`. The first guides visual direction and design critique; the second audits UI implementation against a pinned web-interface guideline snapshot. Read `.kiro/steering/premium-design-workflow.md` for AARAMORA-specific constraints and `docs/THIRD_PARTY_SKILLS.md` for revision and license provenance. The site remains static HTML/CSS/JavaScript with no added runtime dependencies.


## Homepage section dividers · 11 December 2026

The homepage uses two inline SVG waves to transition between the editorial hero and the sage human-support band, then from the support band into the pathways surface. The wave path fill is supplied by the scoped `--parchment` value, so it matches the next section in both Day and Tonight themes. The SVGs are decorative (`aria-hidden`, non-focusable), sit between semantic sections, and do not add headings or alter the four-section structure. The existing support content and navigation remain unchanged.


## Homepage card polish and trust badges · 11 December 2026

Card interactions use shared design tokens: quick, pathway, discovery and support cards lift by 4px and use `--shadow-card-hover` on hover. Keyboard focus is represented on direct-link cards and through `:focus-within` on article cards containing links. Reduced-motion users retain the shadow/focus cue without the vertical translation.

The three primary homepage pathways use quiet, distinct sage, apricot and lavender surface tints. Tonight mode uses darker, muted equivalents while preserving text contrast and the established forest palette. The trust strip presents “Evidence-aware”, “Culturally considered” and “Privacy-conscious” as three text-labelled icon pills; their icons are decorative. The separate points (“No scores or labels”, “Source links shown”, “Review status stated”) remain visible and unchanged.


## Shared footer redesign · 11 December 2026

All 16 active HTML pages use the same four-group footer: Help, Explore, About and Legal. The footer has a decorative SVG wave at its top; the SVG is hidden from assistive technology. At 768px and above the four groups sit in four columns, then reduce to two columns and one column at narrower widths.

The footer no longer links to the unpublished Women’s health draft page. It shows a non-interactive “Women’s health · In review” badge instead. “Send feedback” links to the privacy page’s contact section, with a clear note that feedback is for the site team, not a helpline. That section explains that the current static prototype has no feedback inbox or submission form, so the link does not transmit a message. It points urgent support needs to the existing help page and emergency number.

Existing page-specific footer notes and disclaimers are retained verbatim. The footer remains static HTML/CSS; no form, mail service, account, tracking or backend has been introduced.
