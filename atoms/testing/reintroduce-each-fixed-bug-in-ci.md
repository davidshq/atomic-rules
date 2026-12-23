---
id: testing/reintroduce-each-fixed-bug-in-ci
title: Put each fixed bug back and require its test to fail
kind: guard
summary: A script puts each shipped defect back into the source, runs the test that guards it and fails if the test still passes; it runs in CI on every push.
scope: universal
applies_to: []
tags: [mutation, regressions, ci]
params: {}
requires: []
conflicts: []
related:
  - testing/prove-a-new-check-can-fail
  - testing/mutation-score-floor-in-ci
enforced_by: []
status: draft
---

## Check

A script holds one entry for each fixed defect: a description, the source file, the edit that brings
the defect back, and the test file that guards it. For each entry it applies the edit, builds, runs
that test file and restores the source.

- The run fails if any test passes with its defect in place.
- The source is restored from a copy in memory, also when the run is interrupted, never from git, so
  uncommitted work is safe.
- An edit that no longer matches the source, or a guarding test that no longer exists, is an error,
  not a skip.
- Adding a regression test includes adding its entry.
- CI runs the script on every push.

## Why

Whether a regression test can catch its bug is usually checked once, by hand, if at all. Later edits
to the test or the code can quietly take that ability away. A list of real past defects is small and
fast to check, unlike mutation testing of a whole codebase.

## Notes

In the source the unit tests take about 5 seconds and this check about a minute. No code is copied
here; the source is MIT licensed.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: scripts/mutation-check.mjs
  locator: header comment
  origin: unknown
  backed_by: incident
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: .github/workflows/ci.yml
  locator: unit job, "Mutation check"
  origin: unknown
  backed_by: stated
```
