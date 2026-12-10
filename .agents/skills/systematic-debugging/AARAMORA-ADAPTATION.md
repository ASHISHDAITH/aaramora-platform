# AARAMORA adaptation notes

The upstream Superpowers debugging skill is retained under its MIT license with its Markdown reference techniques. The optional upstream find-polluter.sh helper is not included.

- Translate shell examples to the environment actually in use (often Windows PowerShell 5.1); do not assume bash, Node or Unix utilities are installed.
- For GitHub Actions, inspect the failed step and exact log before editing a file. Preserve the failure message and prove the root cause.
- Do not probe the production site, external APIs or shared infrastructure as a debugging shortcut.
- Do not install packages or run an unreviewed script to reproduce a local issue.
- Apply the TDD skill when a deterministic regression test can represent the defect.
- If the root cause is outside repository source, mark it as needing owner/deployment validation.
