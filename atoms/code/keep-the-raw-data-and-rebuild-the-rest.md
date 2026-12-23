---
id: code/keep-the-raw-data-and-rebuild-the-rest
title: Keep the raw data and rebuild the rest
kind: pattern
summary: Store input exactly as it came and never rewrite it; make every index, summary and export derivable from it with one command.
scope: universal
applies_to: []
tags: [data, recovery]
params: {}
requires: []
conflicts: []
related:
  - code/derive-the-state-do-not-keep-a-second-ledger
  - docs/append-only-histories-are-never-rewritten
enforced_by: []
status: draft
---

## Rule

- Store what comes in unchanged, in files that are only added to.
- Everything else (search index, database, reports) is built from it, and one command deletes and
  rebuilds all of that.
- Check the raw data on its own. An index that removes duplicates hides damage in what it was built
  from.
- Run the rebuild now and then, so that you know it works.

## Why

A bug in the processing then costs a rebuild, not the data. You can also change the form of an index
without a migration.

## Notes

The last bullet of the rule was added in extraction.

## Sources

```yaml
- repo: davidshq/chronicle
  commit: 454d9554bbd1
  path: docs/DEVELOPMENT.md
  locator: Rebuild derived layers from raw; Check raw integrity
  origin: unknown
  backed_by: incident
```
