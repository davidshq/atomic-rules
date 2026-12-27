---
number: 444
id: web/optimistic-updates-roll-back
title: Optimistic updates roll back on failure
kind: rule
summary: Update the interface before the server answers only where a rollback is harmless; keep a snapshot, restore it on error, and refetch when settled.
scope: stack
applies_to: [web]
tags: [state, caching, ui]
params: {}
requires: []
conflicts: []
related:
  - web/query-keys-hold-every-input
enforced_by: []
status: draft
---

## Rule

Show a change before the server confirms it only for small actions that are easy to undo, such as a
vote, a toggle or a reorder. Never do it for a payment, a deletion or anything the user would act
on.

Each optimistic update:

1. cancels running fetches of the same data, so that they cannot overwrite it;
2. keeps a snapshot of the old state;
3. restores the snapshot when the request fails, and tells the user;
4. refetches once the request has settled, either way.

## Why

Without a rollback, a failed write looks like a successful one until the next reload. Where the
action matters, taking it back afterwards is worse than a short wait.

## Further reading

- [TanStack Query: Optimistic Updates](https://tanstack.com/query/latest/docs/framework/react/guides/optimistic-updates):
  the same steps in one library.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/react-native/patterns.md#L62)
- [Nutlope/hallmark](https://github.com/Nutlope/hallmark/blob/04977e15f3dfd6ee4b74c887dac3eb52665d6c92/skills/hallmark/references/microinteractions.md#L54)
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/skill/reference/harden.md#L234)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: Use Optimistic Updates for Better UX
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/tanstack-query-standards.mdc
  locator: Optimistic updates
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/TANSTACK_BEST_PRACTICES.md
  locator: 'Optimistic Updates: Implement Rollback'
  origin: unknown
  backed_by: stated
```
