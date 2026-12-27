---
number: 443
id: web/only-the-data-layer-calls-the-backend
title: Only the data layer calls the backend
kind: rule
summary: Components and UI stores never call the data client; reads and writes go through the hooks in one folder, which handle errors, invalidation and types.
scope: stack
applies_to: [web]
tags: [structure, layers, apis]
params:
  data_folder: the folder that holds the data hooks
requires: []
conflicts: []
related:
  - tooling/encode-a-house-convention-as-a-lint-rule
  - react/server-state-stays-out-of-the-ui-store
enforced_by: []
status: draft
---

## Rule

Components and UI stores do not call the database client or `fetch` themselves. Reads and writes go
through the hooks or functions in `{{data_folder}}`. That is also where errors are handled, caches
are invalidated, and backend rows are converted into the types the components use.

When a component needs a call that does not exist yet, add it there.

## Why

A call made from a component leaves out what the shared layer does: the error message, the cache
invalidation, the validation. Converting types in one place also means that a changed column is
dealt with once.

## Notes

A linter can enforce it by banning the client's import outside that folder;
`tooling/encode-a-house-convention-as-a-lint-rule` shows a project that does.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/flutter-reviewer.md#L87) (part)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/rules/supabase-local-standards.mdc
  locator: Entry points and boundaries
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: Convert Types at the Data Layer, Not in Components
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-curate
  commit: fad532efef24
  path: .cursor/rules/project-local-standards.mdc
  locator: Layering
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/dos-and-donts-standards.mdc
  locator: Don't, call the data client from the wrong layer
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Never Call Supabase Directly from Components
  origin: unknown
  backed_by: stated
```
