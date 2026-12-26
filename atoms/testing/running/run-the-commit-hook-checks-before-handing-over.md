---
number: 330
id: testing/run-the-commit-hook-checks-before-handing-over
title: Run the commit hook's checks yourself before handing over
kind: rule
summary: Before finishing, run the linters and format checks the pre-commit hook would run on the files you changed; do not leave them for the commit to catch.
scope: universal
applies_to: []
tags: [lint, formatting, handover]
params:
  lint_commands: the project's lint and format-check commands
requires: []
conflicts: []
related:
  - tooling/versioned-pre-commit-hook-installed-by-setup
  - code/style-from-config-then-guidelines-then-code
  - testing/three-tiers-of-checks
  - tooling/one-definition-of-what-gets-checked
enforced_by:
  - tooling/versioned-pre-commit-hook-installed-by-setup
status: draft
---

## Rule

Before finishing a change, run the checks the pre-commit hook runs, across the tree: {{lint_commands}}.
Fix what they report.

The hook sees only staged files, and a change can leave files it did not touch failing: an export
removed while another file still imports it, a change to what the linter covers. So run the full
commands over the whole lint scope once before finishing, not only on the changed files.

## Why

When the user commits the work and the hook rejects it, the user has to stop and come back to the agent,
or fix the formatting by hand. The checks take seconds for the agent to run before handing over.

## Variants

The source runs ESLint and a Prettier check for JavaScript, Stylelint for CSS and RuboCop for Ruby, all
inside the dev container.

## Further reading

- [Git: hooks](https://git-scm.com/docs/githooks): when the pre-commit hook runs, and how it can be skipped.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Code Style, Agent checklist, Modern JS bullets two and three
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/js_tooling.md
  locator: Formatting conventions, ESLint paragraph ("run the full lint command before finishing")
  origin: unknown
  backed_by: stated
- repo: davidshq/chronicle
  commit: 454d9554bbd1
  path: CLAUDE.md
  locator: Code Quality, first bullet
  origin: unknown
  backed_by: stated
```
