---
number: 302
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

The mock is seen only by code that imports the module. A function in the same module that calls `request`
still calls the real one. If the test needs that call replaced, move `request` into a module of its own,
or mock what it calls.

## Why

A full replacement returns `undefined` for every export you did not list. The test then exercises a
module that does not exist, and breaks when the code begins to use one more export.

## Notes

The exception for modules that cannot be loaded, and the Jest form, were added in extraction.

Added in review (2026-12-23), not in the source: calls inside the module. Tested with Vitest.

## Further reading

- [Vitest: mocking](https://vitest.dev/guide/mocking): mocking part of a module, and what that does not reach.
- [Jest: mock functions](https://jestjs.io/docs/mock-functions): the same with `jest.requireActual`.

## In other rule sets

- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/writing-good-tests.md#L99)
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/test-driven-development/SKILL.md#L246) (part)

## Sources

```yaml
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/adr/0004-testing-strategy.md
  locator: Mocking Strategy
  origin: unknown
  backed_by: stated
```
