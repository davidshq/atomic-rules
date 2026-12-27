---
number: 277
id: testing/confirm-a-red-first
title: Confirm a red before blaming the code
kind: rule
summary: Before blaming the code for a test failure, rerun it alone, then with its neighbors; one that passes alone and did not crash gets a one-line report.
scope: universal
applies_to: []
tags: [e2e, flaky-tests, diagnosis, reporting]
params: {}
requires: []
conflicts: []
related:
  - testing/check-the-old-version-first
  - testing/never-weaken-a-check
  - testing/concurrent-runs-share-no-writable-state
enforced_by: []
status: draft
---

## Rule

Before treating a test failure as a fault in the code, get a second data point:

1. Rerun the failing test alone, on freshly reset data.
2. If it passes alone, run it again among the tests it failed with.

A failure that passes alone and did not crash points to load or test order first, not to a product
bug. Report it in one line with the run's result. Do not write up a mechanism you have not reproduced,
list it as flaky, propose troubleshooting it, or add it to a known-failures list.

The one-line report is for a suite whose runner retries failed tests, on a machine where timing varies.
If the project treats every intermittent failure as a bug to hunt, do that instead.

What still needs attention: a failure that also fails alone, a crash (even one that passes alone), and
a failure that makes the run as a whole fail. So does the same test failing this way again in later runs:
it may be a race in the product, or state shared between tests.

## Why

In a suite where most assertions are waits with a timeout, browser suites above all, a slow run and a
broken run look the same. A diagnosis made from one red run is often wrong, and where the runner
already retries and forgives such a failure, writing it up costs the user reading time and changes
nothing.

## Seen in practice

In one session the same 33-spec batch produced 8, then 11, then 0 failures as its runtime moved between
about 9 and under 3 minutes: the extra failures tracked slowness. In the same session an expired-token
error was named as the cause of a frozen page; the page had loaded fine, the error could not be
reproduced in 158 attempts, and the real bug was a missing space in an accessible name. Three more
first-pass diagnoses were retracted for the same reason.

## Variants

Another source compares several runs of the same code: when a different test fails each time, the
machine is the cause; a real regression fails the same tests every time.

## Notes

Added in review (2026-12-23), not in the source: a failure that returns in later runs needs attention.

Corrected in review (2026-12-27): the limit on the one-line report moved from these notes to the rule.

## Further reading

- [Fowler: Eradicating Non-Determinism in Tests](https://martinfowler.com/articles/nonDeterminism.html): an
  opposing view: quarantine such a test and fix its cause soon.
- [Google: Flaky Tests](https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html): how often
  they occur in a large code base, and why.

## In other rule sets

- [t3dotgg/tstack](../../../research/5397--t3dotgg--tstack--2026-12-23.md)
- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/antfu-create-pr/SKILL.md#L102) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/e2e-sweep-discipline.mdc
  locator: second paragraph
  origin: unknown
  backed_by: incident
  date: 2026-08-24
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: e2e-sweep-discipline entry
  origin: unknown
  backed_by: incident
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/testing.md
  locator: '"A failure that passes when run again alone, and did not crash, needs nothing"'
  origin: user
  backed_by: stated
  date: 2026-12-08
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: .claude/skills/release/SKILL.md
  locator: 'section 6: "a failure is run again alone before it is treated as real"'
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: docs/test-strategy.md
  locator: The integration suite on this machine
  origin: unknown
  backed_by: incident
```
