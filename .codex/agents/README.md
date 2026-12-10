# Project-scoped Codex reviewer agents

These standalone TOML definitions follow the documented Codex custom-agent format. They are read-only reviewers, not autonomous implementers. Each inherits the parent session's permissions; the read-only boundary is an instruction and should be enforced by the parent workflow as well.

Available roles:

- design-reviewer: visual design and brand quality.
- accessibility-reviewer: semantic HTML, keyboard and assistive technology.
- privacy-security-reviewer: data flow and static-site security.
- wellbeing-content-reviewer: safe, evidence-aware wellbeing content review.
- source-verifier: official-source and date verification.
- test-engineer: test strategy and CI diagnosis.
- docs-maintainer: documentation and provenance consistency.

Codex reads project-scoped agents only when the repository is trusted. Do not configure elevated permissions, alternate providers, secrets or external MCP servers in these role files. The roles must not be represented as actual independent reviews unless they were explicitly invoked and returned findings.
