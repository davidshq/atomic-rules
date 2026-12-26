---
number: 133
id: docs/recurring-chores-show-when-they-are-due
title: Recurring chores show when they are due
kind: rule
summary: List each maintenance task with its interval, the date it was last done and the date it is next due, and update both dates when you do it.
scope: universal
applies_to: []
tags: [maintenance]
params: {}
requires: []
conflicts: []
related:
  - meta/review-the-rules-and-dependencies-periodically
  - testing/keep-manual-scenarios-mapped-to-code
enforced_by: []
status: draft
---

## Rule

Keep one maintenance document with an entry for each recurring task (dependency updates, a backup
test, a key rotation): how often, how to do it, last done, next due. Whoever does the task updates
both dates in the same change. When asked about the state of the project, name the tasks that are
overdue.

## Why

"Monthly" in a guide does not tell anyone whether it was done this month. A date can be compared
with today.

## Notes

Naming the overdue tasks was added in extraction.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/manual/MAINTENANCE.md
  locator: Quarterly Documentation Review
  origin: unknown
  backed_by: stated
```
