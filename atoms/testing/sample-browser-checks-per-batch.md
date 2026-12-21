---
id: testing/sample-browser-checks-per-batch
title: Sample browser checks per batch; sweep only before claiming full coverage
kind: rule
summary: Check a representative sample of affected flows per batch, with success and error paths; ask before big sweeps, and skip what is already verified.
scope: universal
applies_to: []
tags: [manual-testing, browser, scope, machine-time]
params: {}
requires: []
conflicts: []
related:
  - testing/keep-manual-scenarios-mapped-to-code
  - testing/large-runs-once-at-the-end-of-a-change
  - testing/three-tiers-of-checks
enforced_by: []
status: draft
sources:
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: .agents/skills/manual-testing/SKILL.md
    locator: Sampling
    origin: unknown
    backed_by: stated
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: DEVELOPER_GUIDE.md
    locator: Manual testing tracker, second paragraph
    origin: unknown
    backed_by: stated
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: .agents/skills/branch-ui-diff/SKILL.md
    locator: steps 3 and 4
    origin: unknown
    backed_by: stated
---

## Rule

- During incremental development, check a representative sample of the affected browser flows for
  each meaningful batch, including a success and an error path where they apply. A full sweep is not
  the gate for every commit.
- When verification would span many flows, offer a sample: name the flows you propose and the coverage
  you would defer. Once the user agrees, carry out sampling at that level without asking again on each
  commit.
- Before scoping, drop what is already verified: a flow checked against the same baseline, with no
  change to its files since, does not need checking again. Tell the user how many remain, and unless
  they said "all", ask which to run.
- Widen the sample when a check fails or the change is riskier than usual. Run the broad pass
  separately, before declaring full coverage.
- Record the sampled and deferred flows where the work is tracked.

## Why

Browser checks are slow; a full sweep on every commit either stalls the work or gets skipped entirely.
A sample keeps feedback fast, and keeping the full pass for the moment someone claims full coverage
keeps that claim honest.

## Seen in practice

One filtering step found that of 88 matched scenarios, 42 already had a before/after comparison on
record against the same base, which saved hours of browser work.
