---
number: 283
id: testing/every-test-run-has-a-timeout
title: Every test run has a timeout
kind: rule
summary: 'Run tests with a time limit so that a hang ends by itself, and treat a test that nears the limit as a finding: find out why, then fix, split or tag it.'
scope: universal
applies_to: []
tags: [timeouts, slow-tests]
params:
  test_timeout: the time limit for one test
requires: []
conflicts: []
related:
  - testing/three-tiers-of-checks
  - safety/cap-the-memory-of-risky-runs
enforced_by: []
status: draft
---

## Rule

Run tests with a time limit for each test, `{{test_timeout}}`, so that a hang ends by itself. Give the
whole command a limit from outside as well, such as `timeout 10m <command>`: in a runner that keeps the
limit with a timer in the same process, as Vitest does, a loop that never ends also blocks the timer.

When a test comes near the limit or passes it:

1. Find out why: real sleeps, a missing mock, too wide a scope, a deadlock.
2. Tell the user whether it should be made faster, mocked, split or tagged as slow.
3. Fix it when that is reasonable. Skip it only when it is slow for a good reason and cannot be
   fixed in this task, and write the reason in the skip.

## Why

A test that hangs with no limit blocks the agent's session until somebody notices. Raising the limit
hides the cause, which is often a mock that is missing and a real call that is being made.

## Variants

The source uses 120 seconds.

## Notes

Added in review (2026-12-23), not in the source: the limit on the whole command. Tested with Vitest 5.1:
a test with an endless loop and a limit of 1 second was still running after 20.

## Further reading

- [Vitest: testTimeout](https://vitest.dev/config/testtimeout): the limit for one test and its default.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/testing.mdc
  locator: '"Use a timeout"; "Per-test duration limit"'
  origin: unknown
  backed_by: stated
```
