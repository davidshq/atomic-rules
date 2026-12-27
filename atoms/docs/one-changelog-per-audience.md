---
number: 130
id: docs/one-changelog-per-audience
title: One changelog per audience
kind: rule
summary: Keep a changelog for people using the product, behavior only, and one for integrators, with contract changes by name and breaking changes marked.
scope: universal
applies_to: []
tags: [changelog, documentation, release]
params: {}
requires: []
conflicts: []
related:
  - docs/changelog-entry-ships-with-the-change
enforced_by: []
status: draft
---

## Rule

- Keep a changelog for people using the product. Its entries say what they can now do: behavior only, no
  file paths, symbols or change names.
- Keep a separate changelog for integrators. Its entries name the contract objects that changed, and mark
  breaking changes.

## Why

One entry per audience keeps users from wading through schema names, and integrators from guessing at
contracts.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/changelogs.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
  date: 2026-08-10
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/changelog/README.md
  locator: file table and where-does-a-change-go table
  origin: unknown
  backed_by: stated
```
