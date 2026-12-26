---
number: 308
id: testing/mutation-testing-stays-out-of-ci
title: Mutation testing stays on the local machine
kind: rule
summary: Run mutation testing locally and incrementally only; never add a CI workflow or job that runs it.
scope: personal
applies_to: []
tags: [mutation-testing, ci, cost]
params:
  mutation_command: the script that runs mutation testing incrementally
requires: []
conflicts:
  - testing/mutation-score-floor-in-ci
related:
  - testing/mutation-testing-runs-incrementally
enforced_by: []
status: draft
---

## Rule

Mutation testing is a local tool. Run it with the project's script, `{{mutation_command}}`, in
incremental mode. Never add a CI workflow or job that runs it.

## Why

A full mutation run takes hours, and CI starts without the incremental cache, so every CI run would
be a full one, paid for by the minute.

## Notes

`personal`, because it is a decision about cost: `testing/mutation-score-floor-in-ci` pays for a
scheduled run and gets a floor that holds. The source gives 2 to 3 hours for a full run.

## In other rule sets

- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/mutation-testing/references/rule.md#L173) (opposite): run it in CI, on a part of the code small enough
  to keep the job short.

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: CLAUDE.md
  locator: Mutation Testing, Local only
  origin: unknown
  backed_by: stated
```
