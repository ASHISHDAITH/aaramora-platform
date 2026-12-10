# Third-party design skills

Pinned copies are stored under `.agents/skills/`. They are instruction files and reference documentation only. No package install, script execution, dependency or runtime asset is required.

## Anthropic · Frontend Design

- Repository: https://github.com/anthropics/skills
- Source file: https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/SKILL.md
- Repository revision: `c82f95bc9d46711013adb11f692bcd915f559ce0`
- Source blob: `a5333457c414d20d625f307df945842c0952ecc3`
- License: Apache License 2.0. The upstream skill's `LICENSE.txt` is included beside the skill.

## Vercel · Web Design Guidelines

- Skill repository: https://github.com/vercel-labs/agent-skills
- Skill source: https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/web-design-guidelines/SKILL.md
- Skill repository revision: `5a37a6329fbad3666c3207392a6a7c0110e92efb`
- Source blob: `6e67f6e080d104973fe89a7903464c74d980edca`
- The upstream `agent-skills` README declares MIT, but the repository did not contain a separate LICENSE file at the pinned revision. This is noted here rather than inventing a separate license file for that skill.
- Rules snapshot repository: https://github.com/vercel-labs/web-interface-guidelines
- Pinned source file: https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md
- Rules repository revision: `434b7f91364665f2f733b310ec54809bf8f37937`
- The Vercel rules source's MIT license is included as `LICENSE-MIT.txt`. The skill snapshot records the published SHA-256 of the bundled rules: `d246b026f4f29b5823a9cc857f9edf3d2507002e055e32040cadeaf3b38e0234`.

## Local project adaptations

The Vercel skill is pinned to a bundled snapshot and does not fetch mutable instructions at review time. Its static-site instructions are adapted to exclude React/Next.js-only rules. AARAMORA safety, content and architecture rules override generic guidelines. The Anthropic skill is stored as an upstream snapshot; AARAMORA-specific precedence and quality gates are in `.kiro/steering/premium-design-workflow.md` and `AGENTS.md`.

Review upstream terms before redistributing these files outside this project.
