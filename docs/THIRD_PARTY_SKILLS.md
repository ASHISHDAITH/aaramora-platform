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


## Additional pinned upstream skills · 11 December 2026

### KreerC · Accessibility

- Repository: https://github.com/KreerC/ACCESSIBILITY.md
- Skill path: `accessibility/SKILL.md`
- Source revision: `2bf8ddcf87e09dd0caac609abb979cc19aca2555`
- Source blob: `d275eb036e93453c6174ef8d64b206ca989a5063`
- Destination: `.agents/skills/accessibility/`
- License: MIT; upstream `LICENSE.md` is included.
- The upstream skill is retained, with project-specific boundaries in `AARAMORA-ADAPTATION.md`.

### obra · Test-Driven Development

- Repository: https://github.com/obra/superpowers
- Skill path: `skills/test-driven-development/`
- Source revision: `22f0b463e7a5e579904dd6211a520321035526f7`
- Skill source blob: `46838cc9e893c06259e3bdad0fc2425b36242f15`
- Supporting source: `writing-good-tests.md`, blob `d3c4482fd30b4f9084bb61545fe73939a7502c28`
- Destination: `.agents/skills/test-driven-development/`
- License: MIT; upstream `LICENSE` is included.
- The AARAMORA adaptation maps the workflow to existing Python `unittest` conventions and static HTML/CSS/JS work.

### obra · Systematic Debugging

- Repository: https://github.com/obra/superpowers
- Skill path: `skills/systematic-debugging/`
- Source revision: `22f0b463e7a5e579904dd6211a520321035526f7`
- Original skill source blob: `62fc752aaef59a8bbed5d305f4cadc60f8ae07ed`
- Included supporting files: `root-cause-tracing.md`, `defense-in-depth.md`, `condition-based-waiting.md` and the TypeScript example.
- Destination: `.agents/skills/systematic-debugging/`
- License: MIT; upstream `LICENSE` is included.
- Two cross-skill references were adapted to this repository's TDD and release-QA skills. PowerShell/static-site guidance is documented in `AARAMORA-ADAPTATION.md`. The optional upstream shell helper was not copied or executed.

## AARAMORA-authored skills and Codex agents

Six original project skills are maintained under `.agents/skills/`: `skill-authoring-quality`, `static-site-architecture`, `privacy-security-review`, `wellbeing-content-safety`, `india-support-source-verification` and `release-qa`.

Seven project-scoped Codex reviewer profiles are maintained in `.codex/agents/`. They are bounded review roles, inherit parent permissions, and add no runtime.

## Reference-only resources

The research shortlist links to Cloudflare Security Audit, Trail of Bits, Vercel Agent Browser, Playwright, Axe, Pa11y and other repositories. Their complete packs were not copied because they require additional scripts, browser/tool runtimes, platform-specific infrastructure or further per-component license review.

No third-party installer was run. No package, global CLI, browser binary, MCP server, cloud service or agent runtime was added.


## Wellbeing and relationship skills: reviewed, not imported

The 50-candidate research shortlist is maintained separately in docs/WELLBEING_SKILLS_RESEARCH.md. The additional local wellbeing skills and reviewer profiles are original AARAMORA-authored instructions, not copied third-party content.

Selected source checks and decisions:

- heartpunk/motivational-interviewing-skill: inspected README, SKILL.md and LICENSE.txt. The source declares CC-BY-4.0. It was not copied because it directs an agent to practise motivational interviewing as a counselling role.
- Roblis0n/Read-between: inspected README, root SKILL.md and MIT LICENSE. It was not bulk-installed because the complete skill package has many linked references and optional structured-memory/database scripts that conflict with the static site's data boundary.
- tristanmanchester/agent-skills: the surfaced relationship-science-coach skill declares internal-use-only licensing; not copied.
- curiositech/some_claude_skills: inspected README and MIT LICENSE. The README describes 180+ skills and two MCP servers; the collection was not bulk-imported.
- ryan-flow/emotional-support-skill: README inspected, but a standalone root LICENSE was not found at the inspected path. Its crisis contacts are not a verified India directory; not copied.
- pajama-studio/love-skill: no root LICENSE was found at the inspected path; network/memory features are outside the project boundary; not copied.
- YUICHIROOKAMURA/psychological-first-aid: inspected README is minimal and a root LICENSE was not found at the inspected path; WHO's primary guide is preferred.

The catalogue is a discovery shortlist. It does not claim that all 50 repositories had their full code, dependencies, licenses or clinical claims audited. No upstream skill text, code, scripts, MCP server, AI therapy runtime, memory store, dataset or package was installed from these candidates.


## Quiet Space discovery: no upstream audio or puzzle pack imported

The supplementary research section in docs/WELLBEING_SKILLS_RESEARCH.md records GitHub discovery candidates for browser music synthesis, ambient sound, meditation apps, reflective journaling and mindful puzzles. Search results were treated as leads only, not as verified quality or license evidence.

AARAMORA's Quiet Space audio is synthesized locally by the browser after the visitor chooses Start. No third-party music recording, sample or remote audio stream is used. The puzzle and reflection code are original AARAMORA implementation. Product and evidence decisions are in docs/QUIET_SPACE_DECISIONS.md.
