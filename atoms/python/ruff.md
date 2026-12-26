---
number: 510
id: python/ruff
title: Ruff settles Python style
kind: rule
summary: Run the Ruff linter and formatter on every Python file, in the commit hook or CI; write no style rules or checks of your own for what they cover.
scope: stack
applies_to: [python]
tags: [lint, formatting, ruff]
params: {}
requires: []
conflicts: []
related:
  - code/every-exception-carries-its-reason
  - tooling/versioned-pre-commit-hook-installed-by-setup
  - python/docstrings-on-everything
enforced_by: []
status: draft
---

## Rule

Every Python file passes `ruff check` and is formatted with `ruff format`, with one configuration that is
kept in the repo. Run both in the commit hook or in CI.

- If the project wants docstrings, turn on their checks, which are off by default:
  `extend-select = ["D100", "D101", "D102", "D103", "D104", "D105", "D106", "D107"]` under `[lint]` in
  `ruff.toml`.
- If a second linter also runs, turn off the checks that Ruff already makes, so that each finding
  appears once.
- Fix a finding instead of disabling it. Where the rule is wrong, disable that one code on that one
  line (`# noqa: <code>`), with the reason.

## Why

The linter finds these mistakes every time, in the editor and before the merge. A written rule works only
when whoever writes the code remembers it.

## Notes

This rule has no atom of its own, because Ruff reports it:

- public modules, classes, functions and methods have a docstring (D100 to D107; was atom 194).

`python/docstrings-on-everything` keeps its atom: Ruff does not report private names or nested helpers.

Written at the library owner's request, not extracted from a repo. The wording is the agent's. The
sources from a repo are those of the atom it replaces.

## Further reading

- [Ruff, undocumented-public-function (D103)](https://docs.astral.sh/ruff/rules/undocumented-public-function/):
  what the check reports, and why public functions should be documented.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/verification-loop/SKILL.md#L35) (part)
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/docs/how-to/local-development.md#L63) (part)

## Sources

```yaml
- repo: local
  commit: none
  path: session
  locator: request for one linter and formatter atom per stack
  origin: user
  backed_by: stated
  date: 2026-12-25
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: ruff.toml
  locator: '[lint] extend-select D100 to D107'
  origin: user
  backed_by: stated
  date: 2026-12-09
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: .pylintrc.toml
  locator: disabled C0114, C0115, C0116
  origin: user
  backed_by: stated
  date: 2026-12-09
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/DECISIONS.md
  locator: row of 2026-12-09, "Python code gets docstrings (user)"; added with the config in commit 5f3529ba
  origin: user
  backed_by: stated
  date: 2026-12-09
```
