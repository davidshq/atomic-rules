---
number: 194
id: python/lint-enforces-docstrings
title: The linter enforces docstrings
kind: guard
summary: Turn on the linter's missing-docstring checks in the project's config, and turn off the duplicate checks of any second linter.
scope: stack
applies_to: [python]
tags: [docstrings, lint, ruff]
params: {}
requires: []
conflicts: []
related:
  - python/docstrings-on-everything
enforced_by: []
status: draft
---

## Check

In `ruff.toml`:

```toml
[lint]
# Every public module, class, function and method has a docstring.
extend-select = ["D100", "D101", "D102", "D103", "D104", "D105", "D106", "D107"]
```

If a second linter also runs (Pylint in the editor), disable its own missing-docstring checks
(`C0114`, `C0115`, `C0116`) with a comment naming the linter that owns them, so each finding appears
once.

## Why

The rule asks for docstrings on all code, but an agent forgets them in tests and helpers. The linter
flags each one in the quick checks.

## Notes

Ruff's D1xx checks cover public names only. `python/docstrings-on-everything` also asks for them on private
names and nested helpers, which stays a written rule.

## Further reading

- [Ruff, undocumented-public-function (D103)](https://docs.astral.sh/ruff/rules/undocumented-public-function/):
  what the check reports, and why public functions should be documented.

## Sources

```yaml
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
