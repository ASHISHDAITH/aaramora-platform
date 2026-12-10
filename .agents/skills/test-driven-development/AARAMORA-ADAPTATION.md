# AARAMORA adaptation notes

The upstream Superpowers TDD skill is retained under its MIT license. Apply it to this repository as follows:

- The current regression suite is Python unittest under tests/; use the existing conventions and test runner.
- For static HTML/CSS/JS work, write or update a deterministic regression test before implementation when the behaviour can be asserted from source.
- For purely visual judgement, combine source-level tests with browser/screenshot review only when a browser is actually available. Never pretend a static test proves visual quality.
- Do not add a framework, Node package, bundler or test dependency to satisfy a skill example.
- Run the relevant targeted tests and the full project workflow before declaring a change complete. Report pre-existing failures separately.
- Keep test fixtures synthetic; never use personal wellbeing data.
