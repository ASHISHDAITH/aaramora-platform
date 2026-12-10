---
name: static-site-architecture
description: Keep AARAMORA's website static, lightweight, private and offline-aware. Use before architecture, dependency, storage, routing, asset or integration changes.
---

# Static site architecture guard

## Current architecture

AARAMORA is a static HTML, CSS and JavaScript website. Treat the existing repository as the source of truth. Inspect the current files before recommending architectural changes.

## Non-negotiable boundaries

- Keep pages as static HTML, shared CSS and small first-party JavaScript.
- Do not introduce React, Next.js, a bundler, package runtime, server, API, database, authentication, account system or deployment function.
- Do not add analytics, ad pixels, heatmaps, behavioural tracking, third-party runtime scripts or remote embed widgets.
- Do not collect, persist or transmit journal entries, mood/check-in content, appointment notes, safety plans or crisis messages.
- The existing aaramora-theme local-storage preference and the one-time quick-exit tooltip session flag are approved exceptions. Do not add other personal-data storage.
- Keep official support information usable if scripts, external providers or network requests fail.
- Preserve service worker behaviour and offline fallback unless a task specifically addresses them.
- Prefer local assets. External links must be explicit user actions and use safe target/rel attributes where relevant.

## Change sequence

1. Trace the current page, shared CSS/JS, route, service-worker cache and tests affected.
2. State the smallest static implementation.
3. Add/update a regression test before the implementation when the behaviour is testable.
4. Preserve existing IDs, URLs, support copy, crisis numbers and footer disclaimers.
5. Check relative/absolute links and service-worker cache requirements for changed assets.
6. Run relevant Python tests and inspect the diff. Browser checks are separate and must be reported only when actually run.

## Reject or escalate

Stop and report before adding a dependency, runtime service, analytics, account, network submission or new storage area. Explain the data flow and ask for an explicit architecture decision. Do not silently substitute a different stack.
