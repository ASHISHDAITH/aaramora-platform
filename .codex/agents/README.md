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


## Additional wellbeing reviewers

- self-compassion-content-reviewer: self-compassion and non-shaming self-care copy.
- trauma-informed-reviewer: safety, choice, dignity and retraumatization risks.
- relationship-safety-reviewer: consent, boundaries, coercion and relationship safety.
- motivation-language-reviewer: autonomy-supportive motivation without shame or pressure.
- emotional-wellbeing-reviewer: emotion literacy, stress information and optional grounding.
- grief-support-reviewer: non-prescriptive bereavement and loss information.
- peer-support-reviewer: peer-role boundaries, privacy and actual service availability.

All roles are read-only by instruction, inherit the parent session's permissions and are not clinicians, counsellors, crisis workers or legal reviewers. They must not be reported as having run unless explicitly invoked.


## Quiet Space reviewers

- quiet-space-reviewer: local soundscape controls, audio claims, puzzle accessibility and no-pressure interactions.
- reflection-safety-reviewer: static guided-reflection flow, answer privacy, chatbot boundary and human-support routes.

These are read-only reviewer roles. They do not act as clinicians, counsellors, crisis responders or a service receiving visitor notes.
