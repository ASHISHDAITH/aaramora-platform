# AARAMORA Agent Skills and Codex Subagents

**Installation scope:** Project-local, committed to this repository branch. No machine-global Codex configuration was changed.

## Codex discovery locations

- Project guidance: root `AGENTS.md`.
- Skills: `.agents/skills/<skill-name>/SKILL.md`.
- Project-scoped Codex subagents: `.codex/agents/<agent-name>.toml`.
- GitHub Copilot custom-agent profiles: `.github/agents/*.agent.md`.

Codex's current documentation specifies `.agents/skills` for repo skills and `.codex/agents` for project-scoped subagent TOML. Each standalone Codex agent requires `name`, `description` and `developer_instructions`. The custom agents in this repo intentionally use `sandbox_mode = "read-only"`; they inherit the calling session's other settings and the main worker performs approved edits.

Official references:
- https://learn.chatgpt.com/docs/customization/overview
- https://learn.chatgpt.com/docs/build-skills
- https://learn.chatgpt.com/docs/agent-configuration/subagents

## Installed upstream skills

| Local skill | Upstream project | Pinned source | Licence | Included |
|---|---|---|---|---|
| `frontend-design` | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | `c82f95bc9d46711013adb11f692bcd915f559ce0` | Apache-2.0; full LICENSE.txt retained | SKILL.md and full licence |
| `ui-ux-pro-max` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/ui-ux-pro-max) | `8b1c52645dde6310ec1e2635b26ee59cd54a28c1` | MIT; full LICENSE retained | Search/design scripts, general domain datasets and UX/design references. See LOCAL-INSTALL.md for omitted datasets. |
| `web-design-guidelines` | [vercel-labs/web-interface-guidelines](https://github.com/vercel-labs/web-interface-guidelines) | `434b7f91364665f2f733b310ec54809bf8f37937` | MIT; full LICENSE retained | Upstream guideline command plus an AARAMORA-specific local skill wrapper and provenance record. |

### AARAMORA-authored skills

- `aaramora-seo-aeo-geo`: source-backed search, answer-engine and generative-engine discovery checks, structured-data boundaries and noindex safeguards.

- `book-catalogue-research`: separates retailers, publishers, library catalogues, lending systems and archives; governs fair, source-backed benchmarking.
- `book-cover-provenance`: exact-edition matching and five image types (publisher cover, title page, folio, original AARAMORA art, category illustration).
- `reading-library-qa`: catalogue integrity, responsive layout, accessibility and deployment quality gate.

These are local original instructions, not copies of upstream repositories.

## Codex subagents

| Agent name | File | Responsibility | Write access |
|---|---|---|---|
| `book_catalogue_researcher` | `.codex/agents/book-catalogue-researcher.toml` | Bookstore/library/spiritual catalogue research and taxonomy | Read-only |
| `book_cover_curator` | `.codex/agents/book-cover-curator.toml` | Image identity, edition matching, source/rights/alt-text audit | Read-only |
| `reading_library_design_reviewer` | `.codex/agents/reading-library-design-reviewer.toml` | Visual system and bookstore UX critique | Read-only |
| `reading_library_quality_gate` | `.codex/agents/reading-library-quality-gate.toml` | Catalogue, accessibility, cache and preview verification | Read-only |
| `aaramora_discoverability_auditor` | `.codex/agents/aaramora-discoverability-auditor.toml` | Search, AEO/GEO, metadata, crawl and live-route audit | Read-only |

The `aaramora_discoverability_auditor` subagent is a read-only SEO/AEO/GEO reviewer at `.codex/agents/aaramora-discoverability-auditor.toml`. Its GitHub Copilot profile is `.github/agents/aaramora-discoverability-auditor.agent.md`.

The `.github/agents/*.agent.md` files provide equivalent named profiles for GitHub Copilot custom agents. They are not the Codex subagent configuration format.

## UI UX Pro Max local scope

Installed directories:
- `scripts/`: `search.py`, `core.py`, `design_system.py`, `reasoning_contract.py`, `preview.py`.
- `data/`: app-interface, charts, colors, icons, landing, motion, products, React performance, styles, typography, UI reasoning, UX guidelines.
- `data/stacks/`: html-tailwind sample only.
- `references/`: quick-reference and pro-rules.

Not installed: the complete 23-stack library, Google Fonts catalogue/license snapshots, Phosphor upstream icon dump, all upstream tests and fixtures. Do not describe the partial install as the complete upstream repository. The project itself is static HTML/CSS/vanilla JS; `html-tailwind` is retained as an upstream sample dataset but must not be used to prescribe Tailwind for AARAMORA.

## Operational notes

- Codex discovers repo skills from `.agents/skills`; if a just-added skill is not shown, restart the Codex client.
- Project-scoped agent TOML is loaded from `.codex/agents` in a trusted project.
- Agents are separate model runs and use additional tokens. Delegate read-heavy research and audits; avoid simultaneous write-heavy tasks on the same files.
- All agents inherit the parent session's permission policy. Their `read-only` sandbox is an additional guardrail.
- Do not commit global config, secrets, personal email addresses or MCP credentials in this repository.
