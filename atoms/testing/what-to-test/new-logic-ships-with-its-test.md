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
  - testing/test-at-the-right-layer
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

## In other rule sets

- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/CONTRIBUTING.md#L278): "New features or bug fixes without tests raise questions."
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-code-review/references/personas/testing-reviewer.md#L17): "Behavioral changes with no test additions"
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/CONTRIBUTING.md#L54): "Write tests for new functionality."
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/.github/PULL_REQUEST_TEMPLATE/feature.md#L61): "New features require new tests - no exceptions."
- [KentBeck/BPlusTree3](../../../research/415--KentBeck--BPlusTree3--2026-12-23.md) (part): "A new test fails before the code exists"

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
