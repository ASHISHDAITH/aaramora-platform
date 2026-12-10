# AARAMORA agent instructions

## Before front-end or design work

Read these project files before changing the visual interface:

1. `.kiro/steering/design-principles.md`
2. `.kiro/steering/premium-design-workflow.md`
3. `.kiro/specs/aaramora-visual-refresh/requirements.md` and `tasks.md`
4. `brain.md` and `docs/DESIGN_SYSTEM.md`
5. `.agents/skills/frontend-design/SKILL.md` for design direction, composition, typography and critique
6. `.agents/skills/web-design-guidelines/SKILL.md` plus its bundled `references/command.md` for UI audits

Use the two skills for different jobs. Frontend Design sets the art direction; Web Design Guidelines audits the implementation. Neither overrides AARAMORA's product requirements, safety boundaries, approved content or accessibility commitments.

## Architecture and safety constraints

- Keep this project as static HTML, CSS and JavaScript. Do not introduce React, Next.js, a bundler, a server, an API, or a runtime framework.
- Do not remove routes, content, working interactions, media, tests, assets or existing documentation to simplify a redesign.
- Never change approved crisis wording, support numbers, official source links, postpartum guidance or the footer disclaimer without an explicit verified content task.
- Do not add account systems, trackers, analytics, third-party runtime scripts, clinical assessments, diagnoses, a chatbot, or storage/transmission of wellbeing entries.
- Do not add autoplay media, coercive patterns, false urgency, streaks or engagement mechanics. Respect reduced motion.
- Kiran remains a silent visual motif, never a chatbot, person or memory-bearing assistant.
- Use only reviewed and appropriately licensed imagery; do not substitute random stock photos for the existing art direction.

## Premium design workflow

For a design task, first write a short, subject-specific design plan: audience and page job, visual idea, palette, typography, layout, imagery, interaction and accessibility. Compare it with the existing AARAMORA design system and explain which choices are deliberately retained or changed. Do not start by adding generic cards, gradients, pills, shadows or decorative labels.

Implement in small, reviewable changes. Preserve existing content and destinations. Check the result at desktop, tablet and narrow mobile widths, inspect keyboard/focus states, test Tonight mode, and run the relevant tests. Update `brain.md`, `docs/DESIGN_SYSTEM.md`, and Kiro task/spec records when decisions or progress change. Never claim a browser, screen-reader, performance or CI check passed unless it actually ran.
