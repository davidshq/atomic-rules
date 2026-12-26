---
number: 66
id: code/outside-ids-are-a-cache-not-an-identity
title: Another program's ids are a cache, not an identity
kind: rule
summary: Store an outside id together with a property that does not change, compare that property before acting on the id, and find the item again if it differs.
scope: universal
applies_to: []
tags: [sync, identity, integrations]
params: {}
requires: []
conflicts: []
related:
  - code/a-missing-record-is-not-a-delete
  - code/use-the-api-not-another-programs-data-files
enforced_by: []
status: draft
---

## Rule

Do not treat an id that another program assigns as the lasting identity of a thing, unless that
program promises that ids never change or get reused.

- Store with the id at least one property that stays with the thing, such as its creation time or
  its URL.
- Before acting on a stored id, fetch the item and compare that property. If it differs, the id now
  names something else.
- When an id is gone or names something else, find the item again by the stored property. Do not
  conclude that it was deleted.

## Why

Programs renumber their items on import, repair or upgrade. The old id then points at nothing, which
looks like a delete, or at a different item, which is worse, because every later write goes to the
wrong place.

## Seen in practice

A browser gave new ids to about 5,800 bookmarks after a script had changed its data file. Every
stored pair went stale, and the next import created about 5,500 duplicates.

## Variants

The source uses the bookmark's creation time, which survives a renumbering and cannot be edited, and
then its URL.

## Further reading

- [chrome.bookmarks](https://developer.chrome.com/docs/extensions/reference/api/bookmarks): an example
  of how far such a promise goes; ids are unique in one profile and survive a restart, no more.

## Sources

```yaml
- repo: davidshq/bookmarks-raindrop-sync
  commit: 620a3829816c
  path: AGENTS.md
  locator: Never treat an Edge bookmark id as durable identity
  origin: unknown
  backed_by: incident
  date: 2026-09-30
```
