---
number: 99
id: database/aggregate-in-the-database
title: Aggregate in the database
kind: rule
summary: Compute counts, sums and averages in a query or a database function, not from fetched rows; never run one query per row in a loop.
scope: universal
applies_to: []
tags: [performance]
params: {}
requires: []
conflicts: []
related:
  - database/cursor-pagination
  - postgres/function-keeps-query-contract
  - rails/query-through-active-record
enforced_by: []
status: draft
---

## Rule

If the interface needs one number, the query returns one number. Where the client library cannot
express the aggregate, write a database function and call it.

Filter and join in the database too. Fetch related rows for the whole list at once, not with one query
per row in a loop.

## Why

Fetching the rows is slow, and it is wrong as soon as the row limit of the API or of the query cuts
the list: the average is then that of the first rows, and nothing says so.

A query in a loop is fast with three rows and slow with thirty thousand.

## Notes

Added in review (2026-12-27), not in the source: filtering, joining and fetching related rows.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Use RPC Functions for Aggregations
  origin: unknown
  backed_by: stated
```
