---
id: testing/mock-only-the-part-you-replace
title: Mock only the part you replace
kind: rule
summary: When mocking a module, load the real one and override just the functions the test must control, so that the rest behaves as it does in production.
scope: stack
applies_to: [vitest, jest]
tags: [mocking]
params: {}
requires: []
conflicts: []
related:
  - testing/mocks-match-the-real-shape
  - code/no-test-hooks-in-production-code
enforced_by: []
status: draft
---

## Rule

In a module mock, spread the actual module and replace only what the test controls: `{ ...await
vi.importActual("mod"), request: vi.fn() }`, or `jest.requireActual` in Jest. Replace the whole
module only when loading it has side effects or needs something the test environment lacks.

## Why

A full replacement returns `undefined` for every export you did not list. The test then exercises a
module that does not exist, and breaks when the code begins to use one more export.

## Notes

The exception for modules that cannot be loaded, and the Jest form, were added in extraction.

## Sources

```yaml
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/adr/0004-testing-strategy.md
  locator: Mocking Strategy
  origin: unknown
  backed_by: stated
```
