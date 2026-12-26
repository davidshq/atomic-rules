---
number: 449
id: web/query-keys-hold-every-input
title: A query key holds every input that changes the result
kind: rule
summary: Put every input a query depends on into its cache key, build keys with a shared factory, and after a mutation invalidate every query it can change.
scope: stack
applies_to: [tanstack-query]
tags: [caching, state, silent-failures]
params: {}
requires: []
conflicts: []
related:
  - react/server-state-stays-out-of-the-ui-store
  - web/optimistic-updates-roll-back
enforced_by: []
status: draft
---

## Rule

- A query's cache key contains everything that changes its result: filters, sort, page, the user,
  and the role or mode when the query branches on it. When you add a parameter to a query, add it to
  the key in the same edit.
- Build keys with the project's key factory, from broad to narrow (`all`, `lists`, `list(filters)`),
  and use the same factory to invalidate.
- For each mutation, list what shows the changed data: the list, the detail page, every count, total
  or average, and the user's own profile. Invalidate all of them when it succeeds.

## Why

An input missing from the key makes two different questions share one answer: the second user or
filter is shown the first one's data. A key typed by hand in two places drifts, and the invalidation
then matches nothing, without an error. When one query is left out after a mutation, the page the
developer looks at is right and another one still shows the old number, until a reload hides the fault.

## Seen in practice

Deleting a review has to refresh the reviews and also the page of the reviewed item, which shows
their number.

## Notes

Merged in review (2026-12-23): `web/a-change-refreshes-every-query-it-touches` was folded into this
atom.

## Further reading

- [TanStack Query: Query Keys](https://tanstack.com/query/latest/docs/framework/react/guides/query-keys): a
  variable that the query function uses belongs in the key.
- [TkDodo: Effective React Query Keys](https://tkdodo.eu/blog/effective-react-query-keys): one key factory per
  feature, from broad to narrow, by a maintainer of the library.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/performance-optimization/references/optimization-patterns.md#L248)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/vue/patterns.md#L45) (part)
- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/nuxt/references/best-practices-data-fetching.md#L119) (part)

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/tanstack-query-standards.mdc
  locator: Query keys, Best practices
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: Query Key Hierarchical Structure
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/rules/dos-and-donts-local-standards.mdc
  locator: Don't (app), hardcoded query key arrays
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/TANSTACK_BEST_PRACTICES.md
  locator: Always Use Query Key Helpers; Include All Variables That Affect Query Results
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/TANSTACK_BEST_PRACTICES.md
  locator: Invalidate All Affected Queries After Mutations
  origin: unknown
  backed_by: stated
```
