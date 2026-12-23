---
id: code/no-drip-conversions
title: No drip conversions
kind: rule
summary: Do not migrate an old pattern file by file as files are touched; convert it in one named change, or leave it.
scope: universal
applies_to: []
tags: [refactoring, scope]
params: {}
requires: []
conflicts:
  - rails/partials-declare-their-locals
related:
  - workflow/ask-before-structural-churn
  - code/extract-when-responsibilities-pile-up
  - tooling/lint-ratchet-with-a-per-file-baseline
  - code/refactors-ship-as-their-own-changes
enforced_by: []
status: draft
---

## Rule

Do not adopt "convert the old pattern as files are touched" as a way to migrate. Either plan the
conversion as one named change and do it, or leave the old pattern alone.

A line you are changing anyway may take the new form. Do not convert the rest of the file with it.

## Why

An "as you go" cleanup competes with all the other rules that keep producing the old pattern, and the old
pattern wins: the codebase ends up with both, indefinitely, and every reader must know both.

## Notes

This is the opposite answer to `rails/partials-declare-their-locals`, which converts each partial when it
is touched for another reason. A lint baseline (`tooling/lint-ratchet-with-a-per-file-baseline`) is a
middle way: it stops new uses without forcing a sweep.

Changed in review (2026-12-23), on the library owner's decision: the exception for a line that is
being changed anyway, as in `code/no-new-uses-of-deprecated-apis`. It is not in the source.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/pragmatic-refactoring.mdc
  locator: drip conversions sentence
  origin: unknown
  backed_by: stated
  date: 2026-06-23
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: pragmatic-refactoring entry
  origin: unknown
  backed_by: stated
```
