---
id: react/rapid-handlers-read-the-latest-state
title: Rapid handlers read the latest state
kind: rule
summary: A handler that can fire again before the next render computes from the latest state through a reducer or an updater function, not from the render's copy.
scope: stack
applies_to: [react]
tags: [hooks, state]
params: {}
requires: []
conflicts: []
related:
  - web/optimistic-updates-roll-back
  - code/ask-what-can-run-during-each-await
enforced_by: []
status: draft
---

## Rule

For a control that people press quickly (a vote, a counter, a toggle), do not compute the next state
from the variable in the component. Use `setValue(previous => ...)`, or a reducer when several
values change together. If the handler must also send the result, keep the latest state in a ref
that the handler reads and updates.

## Why

The variable belongs to the render in which the handler was made. Two quick clicks both start from
the same old value, so one is lost or the wrong vote is sent.

## Further reading

- [React: Queueing a Series of State Updates](https://react.dev/learn/queueing-a-series-of-state-updates): how
  an updater function receives the latest value.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/REACT_BEST_PRACTICES.md
  locator: Avoid Stale Closures in Rapid State Updates
  origin: unknown
  backed_by: stated
```
