---
number: 73
id: code/read-shared-state-once-per-run
title: Read shared state once per run
kind: rule
summary: Read the state several steps depend on once at the start and pass it to them, so that all steps decide from the same facts.
scope: universal
applies_to: []
tags: [http, performance]
params: {}
requires: []
conflicts: []
related:
  - code/check-the-real-state-before-a-critical-action
  - code/one-rate-budget-for-all-callers
  - code/write-the-new-value-after-its-readers-are-done
enforced_by: []
status: draft
---

## Rule

When several functions in one run need the same outside state (a connection's status, a listing, a
remote record), one function reads it, and the others receive it as an argument. A function further
down does not query it again. The exception is an action with consequences, such as a restart, a delete or
a repair: read the state again right before it.

When one response holds several things that callers want, separate the fetching from the parsing, so
that a caller who needs more than one part fetches once. Functions that fetch and return a single part
can stay for callers who need only that part.

## Why

Each query costs time, and with a rate-limited service part of the limit. Worse, the state can
change between two queries, and two parts of one run then act on facts that contradict each other.

## Seen in practice

A scraper had separate functions for an app's privacy details, similar apps and version history, all
found on the same store page. A combined function now fetches the page once and returns all three.

## Notes

Added in review (2026-12-26), not in the source: the exception, which follows
`code/check-the-real-state-before-a-critical-action`.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/adr/0028-state-passing-pattern-for-detection-functions.md
  locator: Decision
  origin: unknown
  backed_by: stated
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: docs/DEV-DECISIONS.md
  locator: 'App page consolidation: single fetch for privacy, similar, version history'
  origin: unknown
  backed_by: stated
```
