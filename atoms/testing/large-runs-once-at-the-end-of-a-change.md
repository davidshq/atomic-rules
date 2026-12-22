---
id: testing/large-runs-once-at-the-end-of-a-change
title: Large runs go once, at the end of a change
kind: rule
summary: Check each step with fast targeted tests, run the large suite once at the end, size each run to the change, and do not repeat what just ran.
scope: universal
applies_to: []
tags: [test-runs, planning, cost]
params: {}
requires: []
conflicts: []
related:
  - testing/three-tiers-of-checks
  - sourcing/agent-text-is-not-a-user-ruling
  - workflow/count-effort-in-agent-time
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
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: docs/rules/testing.md
    locator: '"No extra just merge or just full…"'
    origin: user
    backed_by: incident
    date: 2026-12-16
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: docs/rules/panel.md
    locator: rule 4, "A run's machine time is the user's time"
    origin: user
    backed_by: stated
    date: 2026-11-18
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

Before proposing any large run:

- Look at what ran last: the run records, and a run in another checkout. A run of that size that just
  ended is not repeated.
- A task you wrote yourself is not a reason to run something. Check it against these rules first.
- A change to the test tools is checked by their unit tests. Running a real step to watch the change
  work is extra: propose it with its time, and run it only if the user says yes.

Never call a run cheap because only a machine runs it. Size each run to what the change can touch: the
smallest set that would show what could break, never the size of the last run by habit. Before a run of
more than a few minutes, say how long it will take and why that size.

## Why

A large run takes tens of minutes of the user's waiting and of a shared machine. A step that moves
code without changing behavior is fully covered by its unit and link tests, and the final run happens
anyway. You do not feel a 40-minute run, but the user does: it is 40 minutes before they can review. A
run that repeats what just ran buys no new information for that time.

## Seen in practice

A 24-minute verification run was proposed after the third step of a change. That step moved unchanged
code, its unit and link tests had passed, and the fifth step ran the full check regardless.

A three-hour uncached run was proposed right after a full run had ended, on a branch that was not
being merged, because the agent's own task list said so. Before that, a 15-minute check and a
five-program run had been started for something the unit tests already covered.

## Notes

Merged in review (2026-12-22): `testing/no-redundant-large-runs` and
`testing/machine-time-is-the-users-time` were folded into this atom.
