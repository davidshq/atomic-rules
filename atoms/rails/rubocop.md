---
number: 511
id: rails/rubocop
title: RuboCop settles Ruby style
kind: rule
summary: Run RuboCop with the rubocop-rails plugin on every Ruby file, in the commit hook or CI; write no style rules or checks of your own for what it covers.
scope: stack
applies_to: [rails]
tags: [lint, formatting]
params: {}
requires: []
conflicts: []
related:
  - code/every-exception-carries-its-reason
  - tooling/versioned-pre-commit-hook-installed-by-setup
enforced_by: []
status: draft
---

## Rule

Every Ruby file passes RuboCop with the `rubocop-rails` plugin, with one configuration that is kept in the
repo. RuboCop formats as well, so no second formatter runs. Run it in the commit hook or in CI. Fix a
finding instead of disabling it. Where the cop is wrong, disable that one cop on that one line, with
the reason.

## Why

The linter finds these mistakes every time, in the editor and before the merge. A written rule works only
when whoever writes the code remembers it.

## Notes

It replaces no other atom. Written at the library owner's request, not extracted from a repo. The
wording is the agent's.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/ruby/coding-style.md#L22)

## Sources

```yaml
- repo: local
  commit: none
  path: session
  locator: request for one linter and formatter atom per stack
  origin: user
  backed_by: stated
  date: 2026-12-25
```
