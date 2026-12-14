# UI UX Pro Max local installation

This is an Agent Skills-compatible project-local install for Codex and other agents that read `.agents/skills`.

## Upstream
- Repository: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Pinned commit: 8b1c52645dde6310ec1e2635b26ee59cd54a28c1
- Original skill location: `.claude/skills/ui-ux-pro-max/`
- Licence: MIT; the upstream LICENSE is preserved here.

## Included
- Search engine and design-system scripts: `search.py`, `core.py`, `design_system.py`, `reasoning_contract.py`, `preview.py`
- General search datasets for styles, colors, charts, landing pages, products, UX, typography, icons, motion, React performance and app-interface guidelines.
- `html-tailwind` stack dataset is included upstream, but it is **not** the project stack and must not be used as an implementation recommendation for AARAMORA's vanilla HTML/CSS/JS pages.

## Intentionally not included
- Other framework stack datasets
- Phosphor upstream icon dumps and Google Fonts licence snapshots
- The 1934-family Google Fonts catalogue is included as a reference dataset only; the project should still select fonts deliberately and check the exact font licence before bundling files.
- Upstream test fixtures and the full upstream test suite.

The skill's general domain searches and design-system workflow work with the included datasets. Do not claim the omitted platform-specific datasets are installed.
