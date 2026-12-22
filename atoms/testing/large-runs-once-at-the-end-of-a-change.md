---
id: testing/large-runs-once-at-the-end-of-a-change
title: Large runs go once, at the end of a change
kind: rule
summary: Within one change, check each step with fast targeted tests and run the large suite once, at the end, unless one of three conditions holds.
scope: universal
applies_to: []
tags: [test-runs, planning]
params: {}
requires: []
conflicts: []
related: [testing/no-redundant-large-runs, testing/three-tiers-of-checks]
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: docs/rules/testing.md
    locator: '"Large runs go once, at the end of a change, not at each step"'
    origin: user
    backed_by: incident
    date: 2026-12-12
---

## Rule

Within one change, or one branch's series of commits, check each step with fast checks aimed at what
it changed. A large run (a whole suite, a run on the test machine) happens once, at the end, not at
each step. For the pre-merge suite, the end is the merge into the main branch.

A large run comes earlier only when one of these holds:

1. The next step depends on a result that only that run can show.
2. The step changes what the program does, not just where code lives, and the fast checks cannot see
   the change.
3. The user asks.

When writing a change's task list, put the large run only in the last group. Before proposing a large
run mid-change, say which of 1 to 3 holds. If none does, do not propose it.

## Why

A large run takes tens of minutes of the user's waiting and of a shared machine. A step that moves
code without changing behavior is fully covered by its unit and link tests, and the final run happens
anyway.

## Seen in practice

A 24-minute verification run was proposed after the third step of a change. That step moved unchanged
code, its unit and link tests had passed, and the fifth step ran the full check regardless.
