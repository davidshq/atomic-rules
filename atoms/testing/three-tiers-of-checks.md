---
id: testing/three-tiers-of-checks
title: Three tiers of checks, each at its own moment
kind: rule
summary: Run targeted tests while working, the quick suite before handing files over, and the full suite at a merge; say what ran, what stood and why.
scope: universal
applies_to: []
tags: [test-runs, handover]
params:
  targeted: the command for tests of what was touched
  quick: the quick suite
  full: the full suite
requires: []
conflicts: []
related: [testing/large-runs-once-at-the-end-of-a-change]
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: docs/rules/testing.md
    locator: rule 6, opening paragraph
    origin: user
    backed_by: stated
    date: 2026-12-06
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/testing/TESTING.md
    locator: Gate layers (do not conflate); Integration-gate subset
    origin: unknown
    backed_by: stated
---

## Rule

- While working, run `{{targeted}}` on what you touched.
- Before handing files over to be staged, run `{{quick}}` in the background.
- `{{full}}` runs before a merge into the main branch, on the commit that will be merged. Say how long
  it will take before starting it.

With each handover, say what ran, what was left standing from an earlier run, and why that is enough.

Write down, in one table, exactly what each layer runs: the push hook, the pull-request wrapper, CI. In a
second source each runs a different subset, and treating any one as full coverage led either to
under-testing (assuming CI ran every browser spec) or to over-testing. List the exact specs a gate runs
rather than describing them, and keep that list in one place: the source's documents give three
different counts for the same gate.

## Why

Each tier answers a different question at a different cost. Running the full suite after every edit
wastes the user's time; running only targeted tests before a merge misses what the edit broke
elsewhere. Saying what ran lets the user judge the handover without asking.
