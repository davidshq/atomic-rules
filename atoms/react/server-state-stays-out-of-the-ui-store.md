---
number: 204
id: react/server-state-stays-out-of-the-ui-store
title: Server data stays out of the UI store
kind: rule
summary: Keep fetched data in the query cache only, shareable view state in the URL, and just interface state in the client store; never copy one into another.
scope: stack
applies_to: [react]
tags: [state, caching, structure]
params: {}
requires: []
conflicts: []
related:
  - web/query-keys-hold-every-input
  - web/only-the-data-layer-calls-the-backend
enforced_by: []
status: draft
---

## Rule

Give each kind of state one home:

- data from the server lives in the query cache. Do not copy it into the client store or into
  component state;
- state that should survive a reload or be shared by link (filters, sort, page, tab) lives in the
  URL;
- interface state (open dialogs, drafts, layout) lives in the client store, or in the component if
  only one uses it. Tables or tabs that each have a sort or a page get a slice each, not one shared
  field.

Compute what can be derived; do not store it.

## Why

Data held in two places goes out of date in one of them, and the interface shows whichever it
happens to read. A sort field shared between two tables sends one table's column name to the other's
query.

## Variants

The sources use TanStack Query for the cache and Zustand for the client store.

## Further reading

- [TanStack Query: does it replace client state?](https://tanstack.com/query/latest/docs/framework/react/guides/does-this-replace-client-state):
  what belongs in the query cache and what is left for a store.
- [React: Choosing the State Structure](https://react.dev/learn/choosing-the-state-structure): avoid redundant
  and duplicated state.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/react-native-patterns/SKILL.md#L72)
- [Nutlope/hallmark](https://github.com/Nutlope/hallmark/blob/04977e15f3dfd6ee4b74c887dac3eb52665d6c92/skills/hallmark/references/flow.md#L60) (part)

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/zustand-standards.mdc
  locator: TanStack Query and data clients; Separate slices per context
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/react-standards.mdc
  locator: State Management; URL state management
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: State Management Separation; Separate Shared State Per Context
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/TANSTACK_BEST_PRACTICES.md
  locator: TanStack Query Manages Server State
  origin: unknown
  backed_by: stated
```
