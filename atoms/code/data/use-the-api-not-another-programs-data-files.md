---
number: 92
id: code/use-the-api-not-another-programs-data-files
title: Use the API, not another program's data files
kind: rule
summary: Never write to a file that another program owns, even when that program is closed; go through its API, or ask when it has none.
scope: universal
applies_to: []
tags: [integrations, data-loss]
params: {}
requires: []
conflicts: []
related:
  - code/outside-ids-are-a-cache-not-an-identity
  - docs/never-hand-edit-generated-files
enforced_by: []
status: draft
---

## Rule

Do not edit, rewrite or restore a data file that belongs to another program (a browser profile, an
application's database or state file), not even while the program is closed. Make the change through
the program's API or its import function. If there is none, ask the user first. Reading a copy of
the file is fine.

## Why

Such a file carries rules that are written down nowhere: checksums, ids, caches that must agree with
it. The program may accept a file it did not write and silently rebuild what does not match.

## Seen in practice

A script rewrote a browser's bookmark file and stored a wrong checksum. On the next start the
browser gave every bookmark a new id. That broke a sync that relied on the ids, which then created
thousands of duplicates and deleted hundreds of bookmarks.

## Further reading

- [How to corrupt an SQLite database file](https://www.sqlite.org/howtocorrupt.html): what goes wrong when
  another process writes to, or copies, a database file directly.

## Sources

```yaml
- repo: davidshq/bookmarks-raindrop-sync
  commit: 620a3829816c
  path: AGENTS.md
  locator: Never edit the browser's Bookmarks file on disk
  origin: unknown
  backed_by: incident
  date: 2026-09-27
```
