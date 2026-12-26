---
number: 50
id: code/keep-the-raw-data-and-rebuild-the-rest
title: Keep the raw data and rebuild the rest
kind: pattern
summary: When a program collects data and builds other forms from it, keep the input exactly as it came; make every index and export rebuildable with one command.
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

When a program collects data and builds other forms from it, such as a log collector, a crawler or an
importer:

- Store what comes in unchanged, in files that are only added to.
- Everything else (search index, database, reports) is built from it, and one command deletes and
  rebuilds all of that.
- Check the raw data on its own. An index that removes duplicates hides damage in what it was built
  from.
- Run the rebuild now and then, so that you know it works.
- One exception to "unchanged": data that must be deleted, such as a secret or personal data that its
  owner wants removed. Take it out of the raw files and rebuild, or the next rebuild brings it back.

This does not apply to an application whose users edit its records: there, the database is the original.

## Why

A bug in the processing then costs a rebuild, not the data. You can also change the form of an index
without a migration.

## Notes

The bullet on running the rebuild was added in extraction.

Added in review (2026-12-23), not in the source: the exception for data that must be deleted.

Narrowed in review (2026-12-23), on the library owner's decision: the atom read as if it covered all
stored data.

## Further reading

- [Event sourcing](https://martinfowler.com/eaaDev/EventSourcing.html): the same idea for a whole
  application, whose state can be discarded and rebuilt from the log of events.
- [GDPR article 17](https://gdpr-info.eu/art-17-gdpr/): when a person can demand that their data be
  erased.

## In other rule sets

- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/preserved-thinking-migration.md#L205) (part)

## Sources

```yaml
- repo: davidshq/chronicle
  commit: 454d9554bbd1
  path: docs/DEVELOPMENT.md
  locator: Rebuild derived layers from raw; Check raw integrity
  origin: unknown
  backed_by: incident
```
