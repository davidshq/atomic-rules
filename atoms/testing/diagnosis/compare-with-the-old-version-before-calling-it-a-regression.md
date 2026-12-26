---
number: 275
id: testing/compare-with-the-old-version-before-calling-it-a-regression
title: Compare with the old version before calling it a regression
kind: rule
summary: When behavior differs from what a scenario expects, replay it on an earlier version first; classify it as regression, old defect or wrong expectation.
scope: universal
applies_to: []
tags: [regressions, manual-testing, triage]
params: {}
requires: []
conflicts: []
related:
  - testing/compare-versions-side-by-side-not-in-place
  - testing/never-weaken-a-check-to-make-it-pass
enforced_by: []
status: draft
---

## Rule

When what you observe differs from what a test scenario expects, do not classify it or propose a fix
yet. First replay the same steps on the same surface on an earlier version of the main branch. Then
classify it as one of:

- a **regression**: the old version behaved as expected;
- a **long-standing defect**: the old version behaved the same way;
- an **unsupported expectation**: the scenario expects something the product never did.

Record the baseline commit and the evidence. If you could only read the old source rather than run it,
say so: reading source is not a replay.

## Why

Without the comparison every difference looks like a regression, and the fix may "restore" behavior
that never existed or change a defect users have adapted to. The three answers call for different
actions, and only the old version can tell them apart.

## In other rule sets

- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/howto-land-a-fix-in-someone-elses-repo.md#L41) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .agents/skills/manual-testing/SKILL.md
  locator: When behavior differs from a scenario
  origin: unknown
  backed_by: stated
```
