---
number: 320
id: testing/prove-idle-before-asserting-nothing-happened
title: Prove the system is idle before asserting that nothing happened
kind: rule
summary: Before asserting that something did not happen, wait until the system reports no pending work, or until a later marker event has arrived; never a sleep.
scope: universal
applies_to: []
tags: [async, flaky-tests, negative-assertions]
params: {}
requires: []
conflicts: []
related:
  - testing/wait-on-state-and-freeze-the-clock
  - testing/prove-a-new-check-can-fail
enforced_by: []
status: draft
---

## Rule

A test that asserts that something did not happen ("not queued", "no message sent") first makes sure
that it would have happened by now:

- Wait until the system reports that it is idle: no handler running or queued, no debounce pending,
  all writes done.
- When the event comes from outside the program, idle is not enough, because the event may not have
  been delivered yet. Trigger a second event after the one under test, one that must be handled, and
  wait for that. If events arrive in order, the first has arrived too.

Do not use a fixed sleep before such an assertion.

## Why

Before a positive assertion, a sleep that is too short fails, and somebody notices. Before a
negative one it passes, because the event has not arrived yet, and the test goes on passing on
broken code.

## Seen in practice

File-watcher tests passed or failed at random on a machine that had run out of watch handles, where
"idle" often meant that an event had been lost or was late.

## Further reading

- [Fowler: Eradicating Non-Determinism in Tests](https://martinfowler.com/articles/nonDeterminism.html): why a
  test never uses a bare sleep to wait.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: docs/test-strategy.md
  locator: Waiting in integration tests, second and third bullets
  origin: unknown
  backed_by: incident
```
