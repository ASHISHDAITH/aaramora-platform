---
name: privacy-security-review
description: Review AARAMORA changes for privacy leakage, unsafe data flow, third-party dependencies and static-site security risks. Use for code reviews, new integrations or release checks.
---

# Privacy and security review

Perform a source-first, defensive review. Do not run penetration tests against production or external services.

## Review surfaces

Inspect the changed files and their data flow for:

- fetch, XMLHttpRequest, sendBeacon, WebSocket, form submission and external action handlers.
- localStorage, sessionStorage, cookies, IndexedDB, cache APIs and service-worker changes.
- Third-party scripts, fonts, embeds, analytics, pixels, remote images and executable dependencies.
- HTML injection, unsafe innerHTML, URL construction, untrusted query parameters and message rendering.
- External links, target blank, rel attributes and navigation/quick-exit behaviour.
- Service-worker scope, cached sensitive content, stale safety information and offline fallbacks.
- Secrets in source, fixtures, logs, examples, agent prompts or documentation.
- New scripts or skill resources that run shell commands, access environment variables or make network requests.

## AARAMORA data boundary

Do not add collection, retention or transmission of wellbeing notes, safety-plan content, appointment summaries, mood data or crisis messages. The existing theme preference and quick-exit tooltip flag are the only approved browser-storage writes. Verify this against site.js rather than relying on this summary alone.

## Findings format

For each finding record:
- Severity: critical, high, medium, low or informational.
- Exact file and line.
- Attacker/user capability and affected data or trust boundary.
- Concrete consequence and evidence from source.
- Smallest safe fix.
- Whether it is confirmed from source or needs validation outside the repository.

Do not label a theoretical concern as a vulnerability without a concrete boundary and consequence. State when deployment settings or third-party behaviour cannot be determined from source.

## Execution limits

- Do not install packages or execute newly downloaded scripts.
- Do not send data to external services or probe production.
- Use dummy content only.
- Do not run destructive commands, mutate deployments or expose secrets.
- A source review is not a complete security audit or penetration test.

Always preserve official help links, crisis wording, privacy disclosures and the static architecture. Keep the currently approved national support routes Tele-MANAS 14416 and emergency response 112 intact during unrelated work. Do not change their labels, source URLs or verification dates without a separate official-source verification task.
