---
number: 99
id: database/aggregate-in-the-database
title: Aggregate in the database
kind: rule
summary: Compute counts, sums and averages in a query or a database function; never fetch the rows and add them up in the client.
scope: universal
applies_to: []
tags: [performance]
params: {}
requires: []
conflicts: []
related:
  - database/page-long-lists-with-a-cursor
  - postgres/compare-the-contract-when-a-function-replaces-a-query
enforced_by: []
status: draft
---

## Rule

If the interface needs one number, the query returns one number. Where the client library cannot
express the aggregate, write a database function and call it.

## Why

Fetching the rows is slow, and it is wrong as soon as the row limit of the API or of the query cuts
the list: the average is then that of the first rows, and nothing says so.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Use RPC Functions for Aggregations
  origin: unknown
  backed_by: stated
```
