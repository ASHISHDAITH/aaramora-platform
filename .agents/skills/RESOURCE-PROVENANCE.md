# Agent resource provenance

This directory contains instruction files and reference material only. No installed file is executed automatically.

## Upstream skills

### Anthropic · Frontend Design

- Repository: https://github.com/anthropics/skills
- Source path: `skills/frontend-design/SKILL.md`
- Pinned repository revision: `c82f95bc9d46711013adb11f692bcd915f559ce0`
- License: Apache-2.0; the upstream license file is included.
- Local adaptations: project precedence is defined by `AGENTS.md` and the AARAMORA steering documents.

### Vercel · Web Design Guidelines

- Repository: https://github.com/vercel-labs/agent-skills
- Source path: `skills/web-design-guidelines/SKILL.md`
- Pinned repository revision: `5a37a6329fbad3666c3207392a6a7c0110e92efb`
- License: the upstream repository README declares MIT; no standalone repository LICENSE was present at the pinned revision.
- The bundled rules snapshot and its MIT license are tracked separately. React/Next.js-only guidance is not a project architecture instruction.

### KreerC · Accessibility

- Repository: https://github.com/KreerC/ACCESSIBILITY.md
- Source path: `accessibility/SKILL.md`
- Pinned repository revision: `2bf8ddcf87e09dd0caac609abb979cc19aca2555`
- Source blob: `d275eb036e93453c6174ef8d64b206ca989a5063`
- License: MIT, included as `accessibility/LICENSE.md`.

### obra · Superpowers

- Repository: https://github.com/obra/superpowers
- Pinned repository revision: `22f0b463e7a5e579904dd6211a520321035526f7`
- License: MIT, included with each copied skill.
- Test-Driven Development source: `skills/test-driven-development/SKILL.md`, blob `46838cc9e893c06259e3bdad0fc2425b36242f15`.
- TDD companion: `writing-good-tests.md`, blob `d3c4482fd30b4f9084bb61545fe73939a7502c28`.
- Systematic Debugging source: `skills/systematic-debugging/SKILL.md`, original blob `62fc752aaef59a8bbed5d305f4cadc60f8ae07ed`. Two companion references were adjusted to name local AARAMORA skills; original upstream content remains otherwise retained.
- Systematic Debugging supporting files: `root-cause-tracing.md`, `defense-in-depth.md`, `condition-based-waiting.md`, and the TypeScript example.
- The optional upstream shell script was not copied or run.

## AARAMORA-authored skills

These are original project documentation, not copied upstream:

- `skill-authoring-quality`
- `static-site-architecture`
- `privacy-security-review`
- `wellbeing-content-safety`
- `india-support-source-verification`
- `release-qa`

## Codex reviewer profiles

The seven TOML reviewer profiles under `.codex/agents/` are AARAMORA-authored. They do not bundle third-party code. They are read-only by instruction, inherit parent permissions and are loaded only by Codex when the repository is trusted.

## Deliberately reference-only

Cloudflare Security Audit, Trail of Bits skill packs, Vercel Agent Browser, Playwright, Axe, Pa11y, Microsoft Accessibility Insights and the broader catalogues are documented in `docs/AGENT_SKILLS_RESEARCH.md`. Their full repository contents were not copied or executed. Some require companion scripts, browser binaries, CLIs, framework runtimes or additional per-component license review.

## Intake rules

Before any future import, verify exact source revision and file path, read all referenced material, inspect scripts and network/tool permissions, confirm license coverage, copy the minimum needed files, retain notices, document local edits and add a project regression test. Never run an upstream installer merely because an imported skill instructs the agent to do so.
