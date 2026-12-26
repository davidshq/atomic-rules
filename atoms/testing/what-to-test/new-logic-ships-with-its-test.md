---
number: 311
id: testing/new-logic-ships-with-its-test
title: New logic ships with its test, in the same pull request
kind: rule
summary: New or materially changed logic in the strict areas gets a unit test in the same pull request; elsewhere, add tests for real behavior changes only.
scope: universal
applies_to: []
tags: [pull-requests, coverage]
params:
  strict_areas: the parts of the code where every logic change needs a test
requires: []
conflicts: []
related:
  - testing/mutation-score-floor-in-ci
  - testing/test-at-the-layer-that-can-see-the-behavior
enforced_by: []
status: draft
---

## Rule

- In {{strict_areas}}, new or materially changed logic gets a unit test in the same pull request.
- Elsewhere, add a test when you change behavior in a meaningful way. Do not rewrite untested code
  wholesale just to add coverage.
- Cover empty states, warnings and configuration flags, not only the happy path.
- Run the unit tests before merging a change that adds or updates them.

The commit or push hook is a backstop, not the step where coverage happens: by the time it runs, the
context is gone. Update assertions on renamed APIs in the same change.

## Why

A test written later is not written. Naming the strict areas, typically pure logic that is cheap to
test, makes the rule checkable without demanding tests for code that only a browser can exercise.

## Seen in practice

A renamed function and a drifted allowlist each failed at push time, after the agent had moved on.

## Variants

The source's strict areas are its API client and utility modules; UI controllers need tests only for
behavior changes. Its mutation-testing scope is set to the same areas.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/js_tooling.md
  locator: Vitest, PR policy
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: stryker.config.mjs
  locator: header comment
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/test-behavior-changes.mdc
  locator: whole rule
  origin: unknown
  backed_by: incident
  date: 2026-07-25
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: test-behavior-changes entry
  origin: unknown
  backed_by: incident
- repo: o19s/splainer-search
  commit: 5a5abc63cdbf
  path: .cursor/rules/GENERAL.md
  locator: '"Create tests when you write new code"'
  origin: user
  backed_by: stated
```
