# AARAMORA agent resources

This directory contains project-scoped skills and guidance for compatible coding agents. It is curated for AARAMORA's static, privacy-first wellbeing information and human-support prototype.

## Installed skills

| Skill | Source | Purpose |
|---|---|---|
| frontend-design | Anthropic | Distinctive visual direction and critique |
| web-design-guidelines | Vercel | UI implementation review; bundled, pinned rules |
| accessibility | KreerC | Accessibility-first implementation and manual review |
| test-driven-development | obra/superpowers | Test-first implementation and regression discipline |
| systematic-debugging | obra/superpowers | Root-cause diagnosis before proposing fixes |
| skill-authoring-quality | AARAMORA | Vet, author and evaluate agent skills safely |
| static-site-architecture | AARAMORA | Protect static HTML/CSS/JS architecture and privacy boundaries |
| privacy-security-review | AARAMORA | Source-first data-flow and static-site security review |
| wellbeing-content-safety | AARAMORA | Evidence, non-diagnostic copy and human-support boundaries |
| india-support-source-verification | AARAMORA | Official-source verification for Indian support routes |
| release-qa | AARAMORA | Regression, accessibility, privacy and documentation release checks |

Upstream skills retain their own license files and source attribution. Project adaptation notes describe which upstream advice is relevant and which examples do not fit this codebase.

## Custom Codex agents

Project-scoped Codex agent profiles live in `.codex/agents/*.toml`. The profiles are read-only reviewers for design, accessibility, privacy/security, wellbeing content, source verification, tests and documentation.

Codex loads project-scoped agent definitions only when the project is trusted. Each profile has the required `name`, `description` and `developer_instructions` fields. See [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents).

## Precedence

1. AARAMORA product, safety, privacy and architecture requirements.
2. `AGENTS.md`, Kiro steering/specification files, `brain.md` and the active tests.
3. AARAMORA-specific skills in this directory.
4. Pinned upstream skills and their references.
5. Reference-only repositories in [the 50-repository research shortlist](../docs/AGENT_SKILLS_RESEARCH.md).

An upstream skill never overrides the project constraints. If a recommendation conflicts with the static architecture, privacy boundary, crisis content or documented product scope, do not apply it.

## Install and update policy

- Skills are checked into this repository under `.agents/skills/`; they are not installed globally to the user's machine.
- Codex agent profiles are project-scoped under `.codex/agents/`; Codex project configuration is loaded only when the repository is trusted.
- No plugin, MCP server, browser binary, package, SDK, server or agent runtime was added.
- Reference-only items are links, not installed code.
- New external resources require source review, full dependency/reference inspection, license verification, a pinned source revision, a specific AARAMORA use case and regression tests.
- Never run an upstream installer or script automatically.

## Security and wellbeing boundaries

Do not add tracking, telemetry, accounts, remote form submission, databases, new storage of wellbeing entries, diagnosis, therapy claims or AI companion behaviour. Preserve official support routes and disclaimers. Treat every external skill as untrusted until read and reviewed.

For current candidate research and disposition, see [AGENT_SKILLS_RESEARCH.md](../docs/AGENT_SKILLS_RESEARCH.md).
