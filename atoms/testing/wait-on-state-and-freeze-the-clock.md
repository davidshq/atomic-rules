---
id: testing/wait-on-state-and-freeze-the-clock
title: Wait on state, and freeze the clock
kind: rule
summary: Tests wait for the state they need, never a fixed sleep, and freeze the clock for any assertion that crosses a date boundary such as today or this week.
scope: universal
applies_to: []
tags: [flaky-tests, time, async]
params: {}
requires: []
conflicts: []
related:
  - testing/confirm-a-red-before-blaming-the-code
  - testing/never-weaken-a-check-to-make-it-pass
enforced_by: []
status: draft
---

## Rule

- Wait for the state an assertion needs (`waitFor`, `findBy...`, polling assertions), never a fixed sleep.
  Debounced saves and toasts that clear themselves are the usual traps.
- When the app restores a setting from the server after first paint, wait until it has settled before
  acting on it, or a click mid-restore is undone.
- Freeze the clock for any assertion that depends on "now": today, due today, this week.

## Why

A fixed sleep is too short on a slow run and wasted time on a fast one, and a test that reads the real
clock fails on the one day its boundary moves. Both look like product bugs when they fail.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/testing/TESTING.md
  locator: Flakiness and maintenance guardrails
  origin: unknown
  backed_by: stated
```
