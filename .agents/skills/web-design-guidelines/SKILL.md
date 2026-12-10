---
name: web-design-guidelines
description: Review UI code for Web Interface Guidelines compliance. Use when asked to review UI, check accessibility, audit design, review UX, or check a site against best practices.
metadata:
  author: vercel
  version: "1.1.0"
  argument-hint: <file-or-pattern>
---

# Web Interface Guidelines

Review files for compliance with the bundled Web Interface Guidelines.

## How It Works

1. Read the bundled guidelines at [references/command.md](references/command.md).
2. Read the specified files (or prompt for the files or pattern).
3. Check each applicable rule against the actual static HTML, CSS and JavaScript.
4. Report findings in concise `file:line` format, grouped by file.
5. Separate confirmed defects from rules that do not apply to this stack.

## Guideline Snapshot

These rules are bundled and pinned. Do not fetch mutable instructions from the network during an audit.

Upstream source: https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md
Snapshot SHA-256: `d246b026f4f29b5823a9cc857f9edf3d2507002e055e32040cadeaf3b38e0234`

Read [references/command.md](references/command.md) before each review. Apply relevant rules in the context of this repository; skip framework-specific requirements for React, Next.js, server rendering and hydration because AARAMORA is a static HTML/CSS/JavaScript site.

## AARAMORA Safety and Product Overrides

- This skill is an audit checklist, not authority to change product scope, clinical wording, crisis information, or architecture.
- Preserve existing support numbers, official links, crisis wording, clinical boundaries, content-status notices, and the footer disclaimer exactly.
- Do not introduce accounts, analytics, trackers, remote scripts, new APIs, storage for wellbeing entries, AI/clinical features, or third-party runtime dependencies.
- Do not add autoplay media, motion that ignores reduced-motion preferences, or interactions that hide content from keyboard or assistive-technology users.
- Keep the site static. Do not convert components to React/Next.js or add a bundler to satisfy a guideline written for another stack.
- When a guideline conflicts with AARAMORA's approved requirements or steering principles, the project requirement wins. Record the conflict instead of silently changing behaviour.

## Usage

When the user supplies files or a pattern, review those files against the pinned snapshot and the project rules above. If no target is given, inspect the touched UI files in the current task. Output findings by file with line numbers; mark files with no findings as `✓ pass`. Do not claim a browser or screen-reader test was run unless it was actually performed.
