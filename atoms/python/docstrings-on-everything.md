---
id: python/docstrings-on-everything
title: Every Python definition gets a docstring
kind: rule
summary: Each module, class, function and method the agent writes or edits gets a docstring, including tests, nested helpers and private names.
scope: personal
applies_to: [python]
tags: [docstrings, lint]
params: {}
requires: []
conflicts: []
related: []
enforced_by:
  - python/lint-enforces-docstrings
status: draft
---

## Rule

Every Python module, class, function and method that you write or edit gets a docstring: tests, nested
helpers and names starting with `_` included. One line saying what it does is enough.

## Why

It keeps new code clean under a linter's missing-docstring checks, which otherwise flag every new
test and helper.

## Seen in practice

The editor's linter kept flagging missing module, class and function docstrings in newly written test
code.

## Notes

This is `personal`: many teams leave tests and obvious private helpers without docstrings on purpose,
and turn the linter's checks off for them.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: working rule 21
  origin: user
  backed_by: incident
  date: 2026-12-09
```
