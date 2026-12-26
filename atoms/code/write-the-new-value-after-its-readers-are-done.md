---
number: 96
id: code/write-the-new-value-after-its-readers-are-done
title: Write the new value after the readers of the old one
kind: rule
summary: When one run both updates a stored value and decides something from the previous one, save the new value in one place, after every reader is done.
scope: universal
applies_to: []
tags: [state, ordering]
params: {}
requires: []
conflicts: []
related:
  - code/write-state-files-atomically
  - code/check-the-real-state-before-a-critical-action
enforced_by: []
status: draft
---

## Rule

Before you save a value that is compared with the previous run's, find everything in the same run
that reads the old one. Save the new value after all of them, in one place. Do not save it early in
the branch where the first check passed.

For example, a job stores how many rows it saw last time:

```
if rows > load(): save(rows)             # too early
...
if rows == load(): warn("no new rows")   # now also true when there are new rows
```

The second check needs the old number, so the save belongs after it.

## Why

A reader that runs after the write compares the new value with itself. It finds no change, and draws
a conclusion that looks reasonable and is wrong.

## Seen in practice

A monitor saved a traffic counter as soon as its first check passed. A later check in the same run
then saw "no new traffic", and reported a routing fault on a healthy connection.

## Notes

The example was added in review (2026-12-24), not in the source.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_PATTERNS.md
  locator: 'Pattern: Defer State Writes When Same-Run Logic Depends on Previous Value'
  origin: unknown
  backed_by: incident
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/ISSUES_AND_TECH_DECISIONS.md
  locator: Patterns We Keep Relearning
  origin: unknown
  backed_by: stated
```
