---
id: testing/confirm-a-red-before-blaming-the-code
title: Confirm a red before blaming the code
kind: rule
summary: Before attributing a browser-test failure to the product, rerun the spec alone on fresh data, then with company; passing alone means load or order.
scope: universal
applies_to: []
tags: [e2e, flaky-tests, diagnosis]
params: {}
requires: []
conflicts: []
related:
  - testing/pass-on-rerun-is-reported-in-one-line
  - testing/compare-with-the-old-version-before-calling-it-a-regression
  - testing/never-weaken-a-check-to-make-it-pass
  - testing/concurrent-runs-share-no-writable-state
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/e2e-sweep-discipline.mdc
    locator: second paragraph
    origin: unknown
    backed_by: incident
    date: 2026-08-24
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/agent-rules-ledger.md
    locator: e2e-sweep-discipline entry
    origin: unknown
    backed_by: incident
---

## Rule

In a browser suite where nearly every assertion is a wait with a timeout, a slow run and a broken run look
the same. Before attributing a failure to product code, get a second data point:

1. Rerun the spec alone, on freshly reset data.
2. Then run it again among the specs it failed with.

If it passes alone, the cause is order or load, not a product bug. Report it that way, and do not write up
a mechanism you have not reproduced.

## Why

In one session the same 33-spec batch produced 8, then 11, then 0 failures as its runtime moved between
about 9 and under 3 minutes: the extra failures tracked slowness. In the same session an expired-token
error was named as the cause of a frozen page; the page had loaded fine, the error could not be
reproduced in 158 attempts, and the real bug was a missing space in an accessible name. Three more
first-pass diagnoses were retracted for the same reason.
