---
id: code/read-shared-state-once-per-run
title: Read shared state once per run
kind: rule
summary: Read the state several steps depend on once at the start and pass it to them, so that all steps decide from the same facts.
scope: universal
applies_to: []
tags: [performance]
params: {}
requires: []
conflicts: []
related:
  - code/check-the-real-state-before-a-critical-action
  - code/write-the-new-value-after-its-readers-are-done
enforced_by: []
status: draft
---

## Rule

When several functions in one run need the same outside state (a connection's status, a listing, a
remote record), one function reads it, and the others receive it as an argument. A function further
down does not query it again.

## Why

Each query costs time. Worse, the state can change between two queries, and two parts of one run
then act on facts that contradict each other.

## Notes

This is about the decisions within one run. Right before an action that cannot be undone, read the
state again: see `code/check-the-real-state-before-a-critical-action`.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/adr/0028-state-passing-pattern-for-detection-functions.md
  locator: Decision
  origin: unknown
  backed_by: stated
```
