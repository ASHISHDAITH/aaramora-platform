# AARAMORA Homepage Research & Design Brief

**Status:** Research-led implementation branch: `feat/homepage-research-led-enhancement`  
**Scope:** Homepage information architecture, visual hierarchy, accessibility, safety visibility, responsive layout and trust communication.

## 1. Executive direction

The homepage should work as a calm, reliable starting point, not a marketing landing page. It should help a visitor answer three questions quickly:

1. Am I in the right place? Explain AARAMORA in plain language and set accurate expectations.
2. Can I reach a person if I need one? Keep verified support and emergency routes easy to find.
3. What is one useful next step? Offer a small number of clear routes without forcing a sequence or requiring an account.

Keep the existing warm ivory, sage, forest-green and restrained turmeric palette. Photography provides context; it must not replace useful content or evidence.

## 2. Research findings and design implications

### 2.1 Health information must be understandable, current and accountable

The NHS health-content standard calls for evidence-based information, clinical or subject-matter review, planned review cycles, clear ownership, inclusive content and WCAG 2.2 AA accessibility. It recommends involving users and recording evidence.

**AARAMORA implications**
- Keep the evidence-aware positioning, but never imply clinical approval where it has not happened.
- Link to the Trust Ledger for source, review and limitation details.
- Display verification dates beside time-sensitive service information and maintain a review owner.
- Use short, concrete descriptions rather than diagnostic language or unexplained clinical terms.

Source: https://service-manual.nhs.uk/content/standard-for-creating-health-content

### 2.2 Accessibility belongs in the structure, not in an overlay

NHS accessibility guidance recommends meaningful headings, one main H1, descriptive link names, clear focus indicators, sufficient contrast, semantic landmarks and assistive-technology testing. WCAG 2.2 adds criteria including focus not obscured and minimum target size.

**AARAMORA implications**
- Preserve one H1 and a logical H2/H3 outline.
- Keep the skip link and visible keyboard focus.
- Aim for 44px touch targets on primary controls, exceeding the WCAG 2.2 AA 24px minimum where practical.
- Do not make meaning depend on colour, hover, position or animation.
- Respect reduced-motion preferences.
- Ensure sticky navigation does not cover focused controls or in-page headings.

Sources:
- https://service-manual.nhs.uk/accessibility/content
- https://service-manual.nhs.uk/accessibility/design
- https://service-manual.nhs.uk/accessibility/new-criteria-in-wcag-2-2

### 2.3 Crisis routes must be easy to locate

Mental-health service standards recommend crisis and after-hours alternatives on the homepage and freely accessible support information. AARAMORA is a navigation and information prototype, not an emergency-response provider.

**AARAMORA implications**
- Keep Tele-MANAS 14416 and Emergency 112 in the support ribbon.
- Retain direct telephone links and official source links in the support section.
- State plainly that AARAMORA cannot receive alerts or dispatch help.
- Do not bury emergency routes in the footer, a chatbot, a modal or a multi-step tool.

Source: https://www.safetyandquality.gov.au/national-standards/mental-health-standards-community-managed-organisations/partnering-consumers-families-and-carers-standard

### 2.4 Content should help visitors complete a task

NHS content guidance recommends understanding user tasks, publishing only what people need for those tasks, using short sentences and paragraphs, and writing descriptive link text.

**AARAMORA implications**
- Keep the first screen focused on what AARAMORA does and two primary actions.
- Make the three main routes distinct: understand, try a small tool, or find a person.
- Keep Relationship Corner and Reading Library secondary to the main tasks.
- Avoid vague links such as “read more”; name the destination.

Source: https://digital.nhs.uk/about-nhs-digital/corporate-information-and-documents/our-style-guidelines/content-style-guide/creating-content

## 3. Homepage assessment

### Strengths to preserve
- Calm, non-judgemental headline and plain-language introduction.
- Direct human-support action in the hero.
- Tele-MANAS 14416 and Emergency 112 visible in the support ribbon.
- Official source links and verification dates beside support information.
- Three understandable pathways, optional pause content, Relationships and Reading Library discovery.
- Trust Ledger route and clear statement that AARAMORA is not therapy, diagnosis or emergency response.
- No account requirement for basic browsing.

### Friction to reduce
- Hero film and copy can compete unless their widths and vertical rhythm are balanced.
- Pathway cards need consistent geometry, image crop and CTA placement.
- Support should feel important without overwhelming the page.
- Privacy wording must not promise more than the deployed code and hosting behaviour can guarantee.
- Remote stock photography creates a third-party request and a performance/privacy dependency.
- All visual changes must work in Tonight Mode, narrow viewports, zoom and keyboard navigation.

## 4. Implemented design decisions

### First screen
- Balanced editorial hero with a constrained text measure and media column.
- Two explicit actions: explore guides and find human support.
- Privacy microcopy now says browsing does not require a profile instead of making an absolute statement about all possible data handling.
- Brand-film frame stays proportional and visually secondary to the headline.

### Human support
- Support ribbon remains above navigation and wraps on narrow screens.
- Phone numbers use tabular numerals and strong visual emphasis.
- Support cards align official source notes consistently.
- The postpartum psychosis warning retains its direct help route.

### Main pathways
- Three equal desktop cards, two-column tablet layout and one-column mobile layout.
- Consistent image ratios, restrained borders and shadows, readable text measures and clear action placement.
- Whole card remains a link with visible keyboard focus.
- Number markers are anchored to the card itself.
- Hover movement is subtle and disabled for reduced-motion users.

### Secondary content
- Optional pause cards use consistent image ratios and aligned content.
- Relationship Corner and Reading Library remain secondary to the three main tasks.
- Trust content is distinct and does not compete with emergency routes.

### Night theme
- Card, caption, support and pathway colours have explicit Tonight Mode values.
- Text remains legible without depending on the day palette.

## 5. Photography guidance

The pathway images should communicate a destination, not imply a real AARAMORA user or verified provider:
- **Understand:** books, notes or a calm learning context.
- **Try something small:** a simple action such as watering a plant or writing a note.
- **Find a person:** a respectful, non-staged conversation in a welcoming setting.

Rules:
- Do not use photography as the only carrier of meaning.
- Use empty alt text when the image is decorative and adjacent text already names the destination.
- Avoid identifiable patient stories, distress imagery, medical stereotypes or imagery mistaken for an actual partner service.
- Keep source/credit records and review licences.
- Current Pexels references are remotely served, not local WebP assets. Evaluate downloading licensed originals, converting to AVIF/WebP and self-hosting with responsive `srcset`, explicit dimensions and long-lived caching in a future performance/privacy pass. Do not claim this is complete until the files are in the repository.

## 6. Accessibility and responsive acceptance criteria

| Area | Acceptance criteria |
|---|---|
| Structure | One H1; ordered section headings; semantic header, nav, main, sections and footer |
| Keyboard | Skip link works; every control is reachable; visible focus is not clipped or obscured |
| Touch | Primary controls target at least 44px where practical |
| Contrast | Body text, muted text, links, controls and focus indicators meet WCAG 2.2 AA contrast |
| Zoom | At 200% and 400%, ordinary content does not create horizontal page scrolling or clipped actions |
| Reflow | At 320px width, no overlap, clipped cards or tiny text |
| Motion | Reduced-motion preference disables non-essential movement |
| Images | Explicit dimensions/aspect ratios; decorative images use empty alt; meaningful images use concise alt |
| Video | Native controls remain available; provide captions/transcript if spoken or meaningful audio is present |
| Night mode | Text, focus, links, warnings and cards remain distinguishable |
| Crisis access | 14416 and 112 remain direct and visible; no login or modal gate |

## 7. Performance acceptance criteria

- Keep hero media deferred until a visitor chooses to play it; do not autoplay.
- Lazy-load below-the-fold images.
- Provide explicit image dimensions to reduce layout shift.
- Prefer self-hosted responsive AVIF/WebP where licensing permits.
- Keep image files proportionate to rendered dimensions.
- Avoid heavy animation, third-party widgets or extra JavaScript for presentation-only needs.
- Verify image response status and content type in production, not just URL presence in HTML.

## 8. Safety, privacy and trust guardrails

- Never describe AARAMORA as a therapist, clinician, crisis service or emergency dispatcher.
- Never imply stock photography depicts an actual user or provider.
- Keep support numbers linked to authoritative sources and maintain verification dates.
- Avoid absolute privacy claims unless code and hosting behaviour substantiate them.
- Do not add symptom scoring, diagnosis, public posting or account creation to the homepage.
- Keep high-risk content and emergency directions plain, direct and easy to scan.
- Clinical content needs source review and appropriate subject-matter approval before publication.

## 9. Validation plan before production

1. Run repository content and site checks.
2. Test at 320px, 375px, 768px, 1024px and 1440px widths.
3. Test keyboard-only navigation, focus visibility, skip link and browser zoom.
4. Test day and Tonight Mode.
5. Test with reduced motion enabled.
6. Verify every homepage link and both telephone links.
7. Check image network requests, dimensions and content types.
8. Check video controls and provide captions/transcript if required.
9. Review with at least one screen-reader/browser combination.
10. Deploy only after checks pass; verify the live Worker and inspect desktop/mobile screenshots.

## 10. References

1. NHS Digital Service Manual, Standard for creating health content: https://service-manual.nhs.uk/content/standard-for-creating-health-content
2. NHS Digital Service Manual, Accessibility guidance for content: https://service-manual.nhs.uk/accessibility/content
3. NHS Digital Service Manual, Accessibility guidance for design: https://service-manual.nhs.uk/accessibility/design
4. NHS Digital Service Manual, New criteria in WCAG 2.2: https://service-manual.nhs.uk/accessibility/new-criteria-in-wcag-2-2
5. NHS England, Creating content: https://digital.nhs.uk/about-nhs-digital/corporate-information-and-documents/our-style-guidelines/content-style-guide/creating-content
6. Australian Commission on Safety and Quality in Health Care, Partnering with Consumers, Families and Carers Standard: https://www.safetyandquality.gov.au/national-standards/mental-health-standards-community-managed-organisations/partnering-consumers-families-and-carers-standard

**Research limitation:** These sources provide content, accessibility and service-design standards. They do not replace direct usability testing with AARAMORA's intended users, an independent accessibility audit, legal/privacy review or clinical review of health content.


## 11. Final homepage finish · 17 December 2026

The final polish adds photographic headers to the Relationship Corner and Reading Library discovery cards. The imagery gives each secondary destination a clear visual cue and reduces the text-only, open-looking card treatment seen in the earlier desktop recording.

- Relationship Corner: Ron Lach, a peaceful conversation in a living room. Pexels source: https://www.pexels.com/photo/a-couple-having-a-conversation-on-the-living-room-8834622/
- Reading Library: Book Hut, an open book in warm sunlight. Pexels source: https://www.pexels.com/photo/cozy-open-book-with-warm-sunlight-35540608/
- The cards retain text-first names and explanations, image alt text describes the scene, and images are lazy-loaded with intrinsic dimensions.
- The footer no longer shows an unconfigured feedback placeholder. “Find a starting point” is grouped with the footer navigation, and the page update date is explicit.
- The service-worker cache advances to v31 so returning visitors do not retain the previous CSS/HTML cache. Regression assertions are updated with the cache release.

This is a visual/content implementation record, not a claim of an independent WCAG audit or user study. Production still requires successful checks, a successful Cloudflare Workers build, route/image verification and manual visual review.


## 12. Screen-recording review and visual refinement · 17 December 2026

A 28.6-second browser recording of the deployed homepage was reviewed. The overall visual system, hero hierarchy, support band, optional-pause pair, discovery cards, trust strip and footer were retained. Two issues were identified and corrected:

1. The three main pathway images did not share a stable visual height. The original image elements were left in normal document flow, allowing intrinsic image dimensions to influence a ratio-constrained wrapper. The final CSS positions each image absolutely inside a fixed 16:10 desktop image frame (16:9 on narrow screens), using object-fit: cover. This preserves consistent card geometry and prevents a wide source image from appearing shallower than the other two.
2. The sticky header allowed scrolling content to show through and compete with navigation labels. The final homepage header uses an almost opaque paper surface, restrained blur and a subtle shadow; Tonight Mode has its own opaque dark surface.

The Relationship Corner discovery photograph was changed to a clear, natural conversation scene (KATRIN BOLOVTSOVA, Pexels photo 4049510). The Reading Library discovery photograph was changed to a calm reading nook (Laxman Khadka, Pexels photo 36051516). Source credits and the no-endorsement qualification are recorded in docs/IMAGE_CREDITS.md.

The trust hand-off, footer spacing, photo windows and responsive layout were tightened. Service-worker cache advanced from v31 to v32, and regression checks now assert the selected images, photo credits, preconnect hint, fixed-ratio frame treatment and v32 cache namespace.

Validation still required before publishing: GitHub content and site checks, Cloudflare Workers Build/deploy, live image response checks, and visual review at desktop and mobile sizes. The source review does not constitute a formal accessibility audit.
