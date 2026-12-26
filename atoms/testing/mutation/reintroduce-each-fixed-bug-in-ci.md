---
number: 326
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
- The script works on a copy of the source in a scratch folder, uncommitted changes included, and never
  edits the working tree. If that is not possible, it restores the source from a copy in memory, never
  from git; a process that is killed outright then leaves the defect behind.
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

Changed in review (2026-12-23): the source edits the files in place and restores them from memory. Working on
a copy was added.

## In other rule sets

- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/afg/references/upstream.md#L28) (part)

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
