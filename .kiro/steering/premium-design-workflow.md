# Premium design workflow for AARAMORA

Use this steering file for homepage, navigation, page-layout, component, typography, imagery, motion and visual-system tasks.

## Required reading

- Read `.agents/skills/frontend-design/SKILL.md` before creating or substantially revising a visual design.
- Read `.agents/skills/web-design-guidelines/SKILL.md` and its bundled `references/command.md` when auditing or reviewing interface quality.
- Also follow `.kiro/steering/design-principles.md`, the active Kiro requirements/design/tasks, `brain.md` and `docs/DESIGN_SYSTEM.md`. Those project files take precedence over general skill advice.

## AARAMORA's design direction

AARAMORA is an India-first, privacy-conscious wellbeing information and human-support navigation prototype. The visual experience should feel calm, editorial, warm and considered, with the trustworthiness of a high-quality independent publication and the care of a quiet reading space.

The existing warm botanical palette and serif/sans pairing are an established brand choice, not a default to replace casually. Make the result distinctive through proportion, hierarchy, typography, carefully selected photography/illustration, image crop, whitespace, restrained texture and a few memorable details. Do not depend on a warm background, serif headline or generic gradient alone to make a page feel premium.

## Quality bar

- Establish one memorable visual idea per page. Keep supporting elements quiet and functional.
- Use an intentional grid, measured line lengths, consistent spacing and a clear type scale. Create hierarchy through size, weight, rhythm and alignment before adding boxes.
- Use cards only when they group genuinely related actions or information. Vary their size and composition according to importance; do not turn every paragraph into a card.
- Keep shadows, borders, rounded corners, uppercase labels, badges and decorative dividers purposeful and restrained.
- Use strong original imagery with consistent art direction and careful crops. Provide accurate alt text, explicit dimensions, lazy-load below-fold images and keep above-fold LCP assets eager.
- Motion should confirm a user action or add one quiet focal moment. Honour reduced-motion settings. No autoplay.
- Support desktop, tablet and mobile without horizontal overflow. Check 1440px, 1024px, 768px, 390px and 360px layouts when relevant.
- Maintain WCAG 2.2 AA intent: readable contrast, clear focus, keyboard operation, semantic structure, labels, alt text and touch targets.
- Keep CSS selectors predictable. Avoid `transition: all`, unnecessary dependencies, layout hacks and JavaScript viewport measurement.
- Prefer first-party assets and local fonts. Do not add remote runtime resources merely to decorate a page.

## Safety and content boundaries

The visual presentation must never weaken or obscure safety information. Preserve approved crisis wording, 112 and Tele-MANAS 14416, official links, source/date notes and the footer disclaimer. Never present AARAMORA as therapy, diagnosis, emergency response or an AI companion. Never imply that Kiran understands or remembers a visitor. Do not add scores, diagnoses, streaks, trackers, user accounts, or persistence of journal, check-in, appointment or safety-plan entries.

## Working method

1. State the page's audience and single primary job.
2. Propose a compact art direction with palette, type, grid, imagery and one distinctive element.
3. Compare it with existing AARAMORA design decisions and avoid generic-template defaults.
4. Implement only the relevant scope; preserve all routes, content and functionality.
5. Critique at multiple breakpoints, in Day and Tonight modes, and with keyboard navigation.
6. Run existing tests and record exact results. Update `brain.md` and design documentation when decisions change.
