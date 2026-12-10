# AARAMORA agent instructions

## Before front-end or design work

Read these project files before changing the visual interface:

1. `.kiro/steering/design-principles.md`
2. `.kiro/steering/premium-design-workflow.md`
3. `.kiro/specs/aaramora-visual-refresh/requirements.md` and `tasks.md`
4. `brain.md` and `docs/DESIGN_SYSTEM.md`
5. `.agents/skills/frontend-design/SKILL.md` for design direction, composition, typography and critique
6. `.agents/skills/web-design-guidelines/SKILL.md` plus its bundled `references/command.md` for UI audits
7. `.agents/skills/accessibility/SKILL.md` and its AARAMORA adaptation note
8. `.agents/skills/test-driven-development/SKILL.md` before feature or bug-fix implementation
9. `.agents/skills/systematic-debugging/SKILL.md` before investigating unexpected behaviour
10. `.agents/README.md` for the skill inventory, precedence and update policy

Use the design skills for their separate jobs. Frontend Design sets art direction; Web Design Guidelines audits implementation. Load the privacy/security, wellbeing-content-safety and India-source-verification skills for the corresponding work. Project-specific Codex reviewer profiles live in `.codex/agents/`; they are read-only by instruction and must not be described as having run unless explicitly invoked. None of these resources overrides AARAMORA's product requirements, safety boundaries, approved content or accessibility commitments.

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


## Agent resource governance

- Follow `.agents/README.md` for the installed skill inventory, precedence and update rules.
- Use `docs/AGENT_SKILLS_RESEARCH.md` as a discovery shortlist, not as approval to install every listed repository.
- Use `.agents/skills/skill-authoring-quality/SKILL.md` before importing or authoring a skill.
- Review the full upstream skill, referenced files, executable scripts, license and exact revision before copying. Keep unreviewed or incompatible resources reference-only.
- Do not install global skills, packages, browser binaries, MCP servers or agent runtimes as part of repository work unless that separate environment change is explicitly approved.
- Codex custom agents are stored in `.codex/agents/*.toml`. They load only when the repository is trusted and inherit parent permissions; role instructions do not replace parent supervision.


## Wellbeing, self-support and relationship content

For work on self-compassion, trauma-informed content, healthy relationships, motivation, emotional regulation, grief or peer support, read the matching skill under .agents/skills/ and the general wellbeing-content-safety and India-source-verification skills. Use the relevant read-only Codex reviewer profile under .codex/agents/ when a focused second review is useful.

These skills and reviewers are editorial quality controls. They are not clinicians, counsellors, crisis responders or legal reviewers. Do not create trauma-processing exercises, clinical motivational-interviewing sessions, diagnoses, treatment plans, partner predictions, relationship manipulation scripts or AI companion behaviour. For violence, coercion, self-harm, child safety or immediate danger, stop ordinary content optimization and require appropriate human review and safe, current support signposting.

Use docs/WELLBEING_SKILLS_RESEARCH.md as a discovery shortlist, not approval to clone or install the listed repositories. Preserve the existing static architecture, privacy boundaries, support routes and disclaimers.


## Quiet Space and private reflection

For changes to quiet-space.html, quiet-space.js or quiet-space.css, read the quiet-space-experience and guided-reflection-and-puzzle skills, plus the quiet-space-reviewer and reflection-safety-reviewer profiles when a focused review is needed.

Audio must remain user-started with pause, stop and volume controls. Do not claim a brain-relief/healing frequency or medical effect. Keep the puzzle no-score and optional. Guided reflection must remain a local static worksheet, not a chatbot; no free-text answers may be stored or transmitted. Preserve Tele-MANAS 14416 and Emergency 112. Use docs/QUIET_SPACE_DECISIONS.md for the evidence and privacy rationale.
