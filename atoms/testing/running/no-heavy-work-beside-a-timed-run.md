---
number: 312
id: testing/no-heavy-work-beside-a-timed-run
title: No heavy work beside a run that has timeouts
kind: rule
summary: While the full suite runs, keep other runs on the same machine small, and hand files over without the quick suite, saying that it has not run.
scope: universal
applies_to: []
tags: [test-runs, timeouts]
params: {}
requires: []
conflicts: []
related:
  - workflow/keep-working-while-a-run-goes
enforced_by: []
status: draft
---

## Rule

While the full suite runs, runs on the machine that shares its cores stay small: the tests of one
package, one tool's unit tests, or one program. Do not start the quick suite. Files are then handed
over without it: say that it has not run, and run it when the full run has ended.

## Why

The suite's programs have timeouts measured on a quiet machine. A build beside them slows them past
those timeouts, and the run fails for a reason that has nothing to do with the code.

## Seen in practice

Two runs of the quick suite beside a merge run doubled one suite's time, from 1,421 to 2,870 seconds,
and failed it and another suite on timeouts.

## In other rule sets

- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/afg/references/run.md#L54) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/testing.md
  locator: '"While just full or just merge runs, runs on the host stay small"'
  origin: user
  backed_by: incident
  date: 2026-12-09
```
