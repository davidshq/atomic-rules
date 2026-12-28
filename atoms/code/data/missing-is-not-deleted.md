---
number: 22
id: code/missing-is-not-deleted
title: A missing record is not proof of a delete
kind: rule
summary: Delete the other copy only on positive evidence that the user deleted it; a failed lookup, a 404 or an entry missing from one snapshot means unknown.
scope: universal
applies_to: []
tags: [sync, data-loss, deletes]
params: {}
requires: []
conflicts: []
related:
  - code/outside-ids-are-a-cache
  - skills/verify-backup
enforced_by: []
status: draft
---

## Rule

In code that syncs or cleans up, delete something only on positive evidence that it should go: a
delete event that carries the item, its presence in the trash, or a saved record that this program
created it.

- A failed lookup, a 404, a changed id or an item missing from one snapshot means "unknown". Unknown
  never leads to a delete. An absence counts only when a complete listing shows it and a second,
  independent one confirms it.
- Right before deleting, check again that no other live copy of the item remains.
- When a record is lost, fall back to the answer that costs the user the least. That is nearly
  always to keep the data.
- Stop and ask when a run would delete more than a set number of items.

## Why

There are many ways for a record to go missing (a crash, a renumbering, a partial response, a bug),
and only one of them is that the user deleted something. Keeping an item by mistake costs one manual
delete. Deleting it by mistake can cost the only copy.

## Seen in practice

A bookmark sync read stale ids as deletions and removed hundreds of bookmarks. In an unrelated
project, a file with no saved record was taken to be one the program had created, which made it
deletable. A review found four separate ways to lose that record.

## Variants

The first source stops deleting at 50 items or 2 percent of the library in 24 hours, whichever is
more, and asks the user to allow or drop the rest.

## Further reading

- [Bisync](https://rclone.org/bisync/): a sync tool that stops when a run would delete more than a set
  share of the files, unless it is told to go on.

## In other rule sets

- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/claude-for-manufacturing/skills/supplier-quote-request/SKILL.md#L297) (part), in a skill for supplier quotes:
  "not found by search, not proof the document does not exist."

## Sources

```yaml
- repo: davidshq/bookmarks-raindrop-sync
  commit: 620a3829816c
  path: AGENTS.md
  locator: Never treat an Edge bookmark id as durable identity, second paragraph
  origin: unknown
  backed_by: incident
  date: 2026-09-30
- repo: davidshq/bookmarks-raindrop-sync
  commit: 620a3829816c
  path: docs/sync-engine.md
  locator: Deletes need evidence; Delete circuit breaker
  origin: unknown
  backed_by: incident
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: docs/test-strategy.md
  locator: Lessons from the defects, "A missing record must read as the safe value"
  origin: unknown
  backed_by: incident
  date: 2026-09-22
- repo: davidshq/bookmarks-raindrop-sync
  commit: 620a3829816c
  path: docs/raindrop-api-best-practices.md
  locator: Deletes and Trash, practice 2
  origin: unknown
  backed_by: stated
```
