---
id: web/a-change-refreshes-every-query-it-touches
title: A change refreshes every query it touches
kind: rule
summary: After a mutation, invalidate each cached query whose result it can change, counts, totals and detail pages included, not only the obvious list.
scope: stack
applies_to: [tanstack-query]
tags: [caching]
params: {}
requires: []
conflicts: []
related:
  - web/query-keys-hold-every-input
  - web/optimistic-updates-roll-back
enforced_by: []
status: draft
---

## Rule

For each mutation, list what shows the changed data: the list, the detail page, every count, total
or average, and the user's own profile. Invalidate all of them when it succeeds, with keys from the
shared key factory.

## Why

The page the developer looks at is right, and another one still shows the old number. No error
appears, and a reload hides the fault.

## Seen in practice

Deleting a review has to refresh the reviews and also the page of the reviewed item, which shows
their number.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/TANSTACK_BEST_PRACTICES.md
  locator: Invalidate All Affected Queries After Mutations
  origin: unknown
  backed_by: stated
```
