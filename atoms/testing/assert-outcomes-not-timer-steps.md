---
id: testing/assert-outcomes-not-timer-steps
title: Run fake timers to the end and assert the outcome
kind: rule
summary: In tests of retries, backoff or polling, run all fake timers and assert the final result, not a sequence of exact timer advances.
scope: stack
applies_to: [javascript, typescript]
tags: [time, async, unit-tests, flaky-tests]
params: {}
requires: []
conflicts: []
related:
  - testing/wait-on-state-and-freeze-the-clock
enforced_by: []
status: draft
---

## Rule

For code that waits (sleep, retry, backoff, countdown), use the test runner's fake timers, run them
to completion (`runAllTimersAsync`), and assert what the code did in the end: the result, the number
of attempts, the error. Do not step through exact advances that repeat the delay formula. Step only
when the delay itself is the behavior under test, or when the timer never ends, such as an interval.

## Why

A test that advances by exact amounts holds a second copy of the timing formula. It breaks when a
delay is tuned, though nothing a caller sees has changed.

## Seen in practice

An audit found retry tests that advanced the clock in exact steps, and so depended on the backoff
formula.

## Notes

Added here, not in the source: the two cases where stepping is right.

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Testing - Use runAllTimersAsync and assert on outcomes (Vitest)
  origin: unknown
  backed_by: incident
```
