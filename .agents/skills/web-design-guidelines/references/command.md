---
description: Review UI code for Vercel Web Interface Guidelines compliance
argument-hint: <file-or-pattern>
---

# Web Interface Guidelines

Review these files for compliance: $ARGUMENTS

Read files, check against rules below. Output concise but comprehensive—sacrifice grammar for brevity. High signal-to-noise.

## Rules

### Accessibility

- Icon-only buttons need `aria-label`
- Form controls need `<label>` or `aria-label`
- Interactive elements need keyboard handlers (`onKeyDown`/`onKeyUp`)
- `<button>` for actions, `<a>`/`<Link>` for navigation (not `<div onClick>`)
- Images need `alt` (or `alt=""` if decorative)
- Decorative icons need `aria-hidden="true"`
- Async updates (toasts, validation) need `aria-live="polite"`
- Use semantic HTML before ARIA
- Headings hierarchical `<h1>`–`<h6>`; include skip link for main content
- `scroll-margin-top` on heading anchors
- Meaningful media needs captions, transcripts, or descriptions as applicable
- Media controls need keyboard support; decorative media needs assistive-tech hiding

### Focus States

- Interactive elements need visible focus
- Never remove outlines without a visible focus replacement
- Use `:focus-visible` where appropriate
- Group focus with `:focus-within` for compound controls
- Sticky headers, footers and overlays must not cover the focused element

### Forms

- Inputs need `autocomplete` and meaningful `name`
- Use correct input types and input modes
- Never block paste
- Labels must be clickable and associated with controls
- Checkboxes/radios need one combined label and hit target
- Keep submit behaviour clear; show inline errors and focus the first error
- Avoid placeholders as a substitute for labels
- Warn before leaving with unsaved changes where appropriate, but do not collect or persist private wellbeing entries

### Animation

- Honour `prefers-reduced-motion`
- Prefer `transform` and `opacity` for animation
- Never use `transition: all`; list properties explicitly
- Keep animations interruptible
- Autoplay motion alongside content needs controls; AARAMORA policy prohibits autoplay media

### Typography

- Prefer the single ellipsis character `…` over three periods
- Use typographic quotation marks where appropriate
- Use non-breaking spaces for units where needed
- Use `font-variant-numeric: tabular-nums` for number columns and comparisons
- Use `text-wrap: balance` or `text-wrap: pretty` on headings where supported

### Content Handling

- Long text must wrap or be constrained without clipping
- Flex children need `min-width: 0` where required
- Handle empty states and unusually long user-provided text

### Images

- Images need explicit dimensions to reduce layout shift
- Below-fold images should use `loading="lazy"`
- Above-fold critical images should not be lazy-loaded
- Decorative images need empty alt text or assistive-technology hiding

### Performance

- Large lists need a deliberate rendering strategy
- Avoid repeated layout reads and writes
- Add preconnect only for essential asset domains
- Critical fonts should use preload only when self-hosted and justified, with `font-display: swap`
- Keep assets compressed and first-party where practical
- Avoid remote runtime assets and heavy JavaScript dependencies

### Navigation and State

- Stateful controls should expose their state and preserve usable navigation
- Links must use anchors so open-in-new-tab and middle-click continue to work
- Destructive actions need confirmation or undo where appropriate
- Keyboard interaction must be complete and visible

### Touch and Interaction

- Touch targets should be comfortably large
- Set `touch-action: manipulation` where appropriate
- Drawers and modal surfaces should contain their own overscroll
- Gestures require tap/click and keyboard alternatives
- Use autofocus sparingly and never steal focus unexpectedly on mobile

### Safe Areas and Layout

- Full-bleed layouts need safe-area insets where appropriate
- Fix horizontal overflow at its source
- Prefer CSS grid and flexbox over JavaScript layout measurements

### Dark Mode and Theming

- Theme controls need accurate accessible state
- Native controls need explicit background and text colours in dark themes
- Page theme colour and browser colour scheme should remain consistent

### Locale and Internationalisation

- Use locale-aware dates, times, numbers and currency where they are user-facing
- Do not infer language from IP address
- Do not publish unreviewed translations

### Hover and Interactive States

- Buttons and links need visible hover and active states
- Interactive state contrast should be stronger than resting state

### Content and Copy

- Prefer active voice and specific action labels
- Error messages should say what happened and the next useful step
- Use plain, user-centred language

### Anti-patterns

Flag zoom restrictions, paste blocking, `transition: all`, missing focus treatment, clickable non-semantic elements, images without dimensions, unlabeled form controls, icon-only buttons without names, hardcoded locale formatting, autoplay without controls, gesture-only interactions, and horizontal overflow.

## Output Format

Group by file. Use VS Code-friendly `file:line` format. State the issue and location. Skip explanation unless the fix is not obvious. Mark clean files with `✓ pass`.
