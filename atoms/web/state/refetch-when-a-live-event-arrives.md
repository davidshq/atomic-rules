---
number: 450
id: web/refetch-when-a-live-event-arrives
title: Refetch when a live event arrives
kind: rule
summary: Treat a realtime event as a sign that something changed and refetch the query; the payload is one bare row without its joined data.
scope: stack
applies_to: [web]
tags: [realtime, caching]
params: {}
requires: []
conflicts: []
related:
  - web/query-keys-hold-every-input
  - supabase/each-subscription-has-a-name-and-a-watched-status
enforced_by: []
status: draft
---

## Rule

When a database change event arrives, invalidate the queries that show that row, and do not write
the payload into the cache. For a deletion, drop the cached entry. Write a payload directly only if
it holds every field the view uses.

## Why

The event carries the columns of one table. The view shows that row joined with names, pictures and
counts, which would vanish or go stale.

## Further reading

- [TkDodo: Using WebSockets with React Query](https://tkdodo.eu/blog/using-web-sockets-with-react-query):
  invalidating on an event, by a maintainer of the library.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/dev/REALTIME_PATTERNS.md
  locator: Why invalidate instead of setQueryData?
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/TANSTACK_BEST_PRACTICES.md
  locator: Use `invalidateQueries` Over `setQueryData` When Unsure
  origin: unknown
  backed_by: stated
```
