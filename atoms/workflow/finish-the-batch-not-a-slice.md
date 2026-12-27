---
number: 475
id: workflow/finish-the-batch-not-a-slice
title: Finish the requested batch, not a convenient slice of it
kind: rule
summary: When asked for the next step of a plan, do the whole next batch with its acceptance checks; do not hand back after one helper or test.
scope: universal
applies_to: []
tags: [planning, completion, reporting]
params: {}
requires: []
conflicts: []
related:
  - testing/never-weaken-a-check-to-make-it-pass
  - testing/record-only-the-coverage-actually-run
enforced_by: []
status: draft
---

## Rule

When the user says to do the next step of a plan, do the whole first incomplete batch, including its
acceptance criteria. "Continue", "do it" and "do more" mean keep going through that batch and its
checks.

- A preparatory subtask is not completion. Do not stop after one extracted method, helper or test to
  ask for the next instruction, and do not offer a commit message or move the plan forward until every
  check of the batch passes.
- Give progress updates at meaningful points, but hand back only when the batch is complete or a
  concrete blocker stops it.
- If a blocker stops it, write in the plan the exact blocker and the smallest safe step that would
  clear it, report the batch as incomplete, and stop there.

## Why

An agent that stops after the first piece makes the user drive every step, and one that calls the
first piece "done" leaves a plan that says a batch is finished when its checks have never run. Either
way the user ends up checking the state by hand.

## In other rule sets

- [gsd-build/get-shit-done](../../research/64007--gsd-build--get-shit-done--2026-12-23.md)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: General Configuration / Execution, "Complete requested batches, not convenient slices"
  origin: unknown
  backed_by: stated
```
