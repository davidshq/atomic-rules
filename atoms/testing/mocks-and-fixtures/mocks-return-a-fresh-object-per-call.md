---
number: 305
id: testing/mocks-return-a-fresh-object-per-call
title: Mocks return a fresh object per call
kind: rule
summary: A mocked fetch returns a new object on every call, never one shared reference, so a test cannot pass because the code mutated what it read.
scope: universal
applies_to: []
tags: [mocking, state]
params: {}
requires: []
conflicts: []
related:
  - code/no-test-hooks-in-production-code
  - testing/test-at-the-layer-that-can-see-the-behavior
enforced_by: []
status: draft
---

## Rule

A mock of a data-fetching function returns a freshly built object on each call: a factory, not a
constant. Mock the project's API layer, not a component's internal state.

In Vitest and Jest, `mockResolvedValue({ ... })` is such a constant: every call gets the same object. Write
`mockImplementation(async () => ({ ... }))` instead.

## Why

When every call returns the same object, code that edits the object in place and then refetches sees its
own edits come back, so refresh and discard tests pass whether or not the code is right.

## Seen in practice

Same-reference mocks hid a bug that discarded a settings form's input, for months.

## Notes

Added in review (2026-12-23), not in the source: `mockResolvedValue`. Tested with Vitest.

## In other rule sets

- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/vitest/references/features-mocking.md#L37) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/testing-patterns.mdc
  locator: harness paragraph
  origin: unknown
  backed_by: incident
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: testing-patterns entry
  origin: unknown
  backed_by: incident
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/adr/0049-colocated-api-contract-tests.md
  locator: Decision
  origin: unknown
  backed_by: incident
```
