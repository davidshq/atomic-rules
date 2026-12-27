---
number: 266
id: testing/a-test-that-cannot-load-its-code-fails
title: A test that cannot load its code fails
kind: rule
summary: Never hide a failure to load the code under test in a helper or setup step; the test must fail with that error instead of passing without running it.
scope: universal
applies_to: []
tags: [test-helpers, false-passes]
params: {}
requires: []
conflicts: []
related:
  - testing/prove-a-new-check-can-fail
  - testing/set-and-verify-the-test-environment-before-fixtures
enforced_by: []
status: draft
---

## Rule

A test helper or setup step that loads the code under test lets a load failure through, so that the
test fails with a clear message. Do not suppress the error output or force success (`2>/dev/null ||
true`, an empty catch block, an optional import) on such a step.

Where the test language goes on after a failed command, as a shell does, check each setup call:
`setup_fixture ... || fail "fixture setup failed"`.

## Why

When the code never loaded, an assertion may not run, or may run against an old definition. The test
then passes and says nothing.

## In other rule sets

- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/.github/workflows/bug-test.md#L254) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: Summary, item 47
  origin: unknown
  backed_by: incident
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/testing/TEST_MAINTENANCE.md
  locator: Common Fixture Parameter Mistakes
  origin: unknown
  backed_by: stated
```
