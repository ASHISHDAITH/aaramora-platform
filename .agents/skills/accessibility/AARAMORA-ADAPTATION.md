# AARAMORA adaptation notes

The upstream accessibility skill is retained as a pinned MIT-licensed source. Apply these project-specific boundaries alongside it:

- This site is static HTML/CSS/JavaScript. Ignore framework-specific React/Vue/Angular advice unless the architecture is explicitly changed.
- Follow .kiro/steering/design-principles.md, .kiro/steering/premium-design-workflow.md, and WCAG/WAI-ARIA primary references.
- Automated static checks do not establish conformance. Keyboard, zoom/reflow, screen-reader and assistive-technology behaviour require actual human/device testing.
- Do not disable zoom or keyboard access, remove visible focus, or depend on color alone.
- Preserve the existing language and crisis-help boundaries. Do not publish draft translations as approved.
- The skill cannot certify a page, product or organization as WCAG conformant.
