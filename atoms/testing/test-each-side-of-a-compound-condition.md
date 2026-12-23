---
id: testing/test-each-side-of-a-compound-condition
title: Test each side of a compound condition
kind: rule
summary: For a condition such as `a && b`, add one case where only `a` holds and one where only `b` holds; otherwise swapping `&&` for `||` goes unnoticed.
scope: universal
applies_to: []
tags: [coverage]
params: {}
requires: []
conflicts: []
related:
  - testing/prove-a-new-check-can-fail
  - code/name-a-condition-that-is-not-obvious
enforced_by: []
status: draft
---

## Rule

When code decides on two conditions together, the tests include a case for each condition holding
alone, besides the case where both hold.

## Why

Tests with "both true" and "both false" give the same result for "and" and for "or", so they pass on
the wrong operator, at full line coverage.

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/TESTING.md
  locator: Pragmatic Approach
  origin: unknown
  backed_by: stated
```
