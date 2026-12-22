---
id: testing/drift-checks-read-both-sides
title: A drift check reads both sides
kind: guard
summary: When two layers must list the same ids, the check parses both real sources and compares them; a test that restates one side's list proves nothing.
scope: universal
applies_to: []
tags: [drift, contracts, ci]
params: {}
requires: []
conflicts: []
related:
  - code/one-constant-for-values-two-layers-share
  - testing/shared-fixture-for-cross-language-contracts
  - database/commit-a-stamped-schema-snapshot
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: scripts/verify-list-column-catalog.mjs
    locator: header comment
    origin: unknown
    backed_by: incident
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: scripts/verify-filter-rrule-lockstep.mjs
    locator: header comment
    origin: unknown
    backed_by: stated
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: scripts/verify-design-system-components-catalog.mjs
    locator: header comment
    origin: unknown
    backed_by: stated
---

## Check

Where the client and the server (or the code and a catalog document) must agree on a set of ids, and
they cannot share one constant:

- A script reads the client's list from its source file and the server's from the server's definition,
  for example a validator in a committed schema snapshot, and fails on any difference in either
  direction.
- It runs in the push hook and in CI.
- What is a product decision on one side only (labels, defaults, subsets) stays out of the comparison.

## Why

A check that restates one side cannot see the other: it passes whenever both edits are made to the same
side.

## Seen in practice

An earlier tripwire was a unit test that asserted the client's array against an expected list in the
test. Adding an id meant updating both the array and the expected list, so the test passed and the change
still shipped a runtime "unknown column id" error from the server.

## Notes

The source runs three: list columns and sort ids against the server's validator, filter values and a
recurrence pattern against their parsing functions, and the CSS components against the design-system
catalog page.
