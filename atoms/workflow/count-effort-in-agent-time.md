---
number: 468
id: workflow/count-effort-in-agent-time
title: Count effort in the agent's time, not a person's
kind: rule
summary: When weighing whether something is worth doing, estimate how long the agent takes, and name the cost that actually remains.
scope: universal
applies_to: []
tags: [estimates, recommendations]
params: {}
requires: []
conflicts: []
related:
  - testing/large-runs-once-at-the-end-of-a-change
enforced_by: []
status: draft
---

## Rule

When weighing whether something is worth doing (a recommendation, a plan, "now or later"), estimate
how long you take to write and check it, not how long an engineer would. Work that is a day for a
person is often minutes here. So "not worth the effort", "not used often enough to repay the work" and
"wait until it next needs a change" are not reasons by themselves.

What still counts: a risk to correctness; a cost that stays (more code to maintain, disk, CI time);
the machine time of a run; the user's time to read, decide and stage; and scope the user has not asked
for. Say which of these applies, or recommend doing it.

## Why

An agent's sense of effort comes from text written by people, for whom a refactor is a week. Carried
over unchanged, it argues against work that would cost minutes, and the user gets advice calibrated to
someone else's costs.

## In other rule sets

- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/CLAUDE.md#L400) (part)
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/tools/skill-validator.md#L282) (opposite): give no time estimates, because the speed of an agent
  varies too much.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/panel.md
  locator: rule 4, "Count effort in Claude's time, not a person's"
  origin: unknown
  backed_by: stated
```
