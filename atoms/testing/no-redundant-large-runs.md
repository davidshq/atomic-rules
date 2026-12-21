---
id: testing/no-redundant-large-runs
title: No large run that the next one would cover anyway
kind: rule
summary: Before proposing a large run, look at what ran last; an unmerged branch gets no full run, and the agent's own task list is not a reason.
scope: universal
applies_to: []
tags: [test-runs]
params: {}
requires: []
conflicts: []
related: [testing/large-runs-once-at-the-end-of-a-change, sourcing/agent-text-is-not-a-user-ruling]
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: docs/rules/testing.md
    locator: '"No extra just merge or just full…"'
    origin: user
    backed_by: incident
    date: 2026-12-16
---

## Rule

- The pre-merge suite runs at a merge into the main branch, and only then. A branch that is not being
  merged gets no full run of its own; its tasks say "at the next merge", never "after the commit".
- Before proposing any large run, look at what ran last: the run records, and a run in another
  checkout. A run of that size that just ended is not repeated.
- A task you wrote yourself is not a reason to run something. Check it against these rules first.
- A change to the test tools is checked by their unit tests. Running a real step to watch the change
  work is extra: propose it with its time, and run it only if the user says yes.

## Why

A run that repeats what just ran, or what will run at the merge anyway, buys no new information for
hours of machine time.

## Seen in practice

A three-hour uncached run was proposed right after a full run had ended, on a branch that was not
being merged, because the agent's own task list said so. Before that, a 15-minute check and a
five-program run had been started for something the unit tests already covered.
