---
number: 293
id: testing/keep-a-code-to-test-table
title: Keep a table from code to its tests
kind: rule
summary: When neither the test runner nor the file layout shows which tests cover which code, keep a table that does; pick tests by it and keep it current.
scope: universal
applies_to: []
tags: [test-selection, documentation]
params:
  test_table: the path of the table from code to tests
requires: []
conflicts: []
related:
  - testing/three-tiers-of-checks
  - testing/map-scenarios-to-code
enforced_by: []
status: draft
---

## Rule

When the test runner cannot select the affected tests itself, and tests do not sit beside their source
files, keep a table in {{test_table}} that maps each file or area of the code to the tests that cover it.

When you change code, run the tests in its row, and those of its callers when the change reaches them. Do
not run the whole suite for a small change. When you add, move or split a source or test file, update its
row.

## Why

Where file names do not show which tests belong to which code, an agent either runs everything,
which is slow, or guesses, which misses some.

## Notes

Corrected in review (2026-12-27): the limit on where a table is needed moved from these notes to the rule.

## Further reading

- [Vitest: command line](https://vitest.dev/guide/cli.html): `vitest related` and `--changed` pick the affected
  tests, which makes the table unnecessary there.

## In other rule sets

- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/CONTRIBUTING.md#L594) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/testing/RELEVANT_TESTS.md
  locator: whole file
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/testing.mdc
  locator: '"Run relevant tests for your changes"'
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: openspec/config.yaml
  locator: rules.tasks, first item
  origin: unknown
  backed_by: stated
```
