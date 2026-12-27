---
number: 185
id: postgres/compare-the-contract-when-a-function-replaces-a-query
title: Compare the whole contract when a function replaces a query
kind: rule
summary: When moving a query into a database function, compare its columns, filters, input normalization, row counts and cancellation with the old call.
scope: stack
applies_to: [postgres]
tags: [functions, migrations, silent-failures, contracts]
params: {}
requires: []
conflicts: []
related:
  - workflow/preserve-behavior-unless-authorized
  - testing/mocks-match-the-real-shape
enforced_by: []
status: draft
---

## Rule

When you replace a client-side query with a database function or a view, compare the old call with
the new one, item by item:

- **columns:** each column the old query selected, and the interface uses, is in the function's
  return type;
- **filters:** a filter that took a list still takes a list, not only its first value;
- **normalization:** what was done to the indexed text (case, accents) is also done to the search
  input;
- **counts:** a join added for a filter does not repeat rows and inflate the total. Use `EXISTS`;
- **cancellation:** an abort signal on the old call is attached to the new one.

Then run the new call against real data. Tests that mock it cannot see any of these.

## Why

None of these mistakes raises an error. A missing column arrives as null, a dropped filter returns
more rows, and an inflated count looks like a number.

## Seen in practice

One move of a search into a database function produced every fault on this list: three columns came
back null, only the first of several languages was used, accented words were dropped, totals counted
duplicates, and a slow search could no longer be cancelled.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: Full-Text Search (FTS), all entries
  origin: unknown
  backed_by: incident
  date: 2026-03-26
```
