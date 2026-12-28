---
number: 304
id: testing/mocks-match-the-real-shape
title: Mocks match the shape of what they replace
kind: rule
summary: Before mocking a query, hook or module, read the real one and return the same names and fields; complete it from a typed factory, not a partial guess.
scope: universal
applies_to: []
tags: [mocking, contracts, fixtures]
params: {}
requires: []
conflicts: []
related:
  - testing/fresh-mock-objects
enforced_by: []
status: draft
---

## Rule

Before writing a mock, open what it replaces and copy its real shape: the column names a query
returns, the fields of a hook's result, every export the code under test calls.

- Build mocks from a shared, typed factory with overrides, so that a changed contract breaks the
  factory instead of being missed.
- Do not cast a partial object to the full type to silence the compiler.
- After moving a module, point its mocks at the path the code under test now imports, not at a file
  that only re-exports it.

## Why

A mock with invented fields tests the code against a contract that does not exist. The suite stays
green while the real call returns something else, and the mock hides the very bug the test was meant
to find.

## Seen in practice

A controller test's mock returned two columns with names the real query never uses, while the
consumers read five others.

In a second source, a database function left out three columns the interface needed. The values were
silently null, and no test failed, because the mocked row was not checked for completeness either.
Its linter forbids casting a mock to `never`, so that tests fail on a stale contract.

## Further reading

- [Software Engineering at Google, Test Doubles](https://abseil.io/resources/swe-book/html/ch13.html): what a
  stand-in for the real code costs, and when to prefer the real one.

## In other rule sets

- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/tdd/SKILL.md#L32): "returns, raises or writes something the real dependency never would"
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/writing-good-tests.md#L119): "Mirror real data completely."
- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/vitest/references/features-mocking.md#L119) (part): "so the factory's return value is type-checked"

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Testing - Controller mocks must match real DB query shapes
  origin: unknown
  backed_by: incident
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Module relocation - Vitest mocks must target canonical import paths
  origin: unknown
  backed_by: incident
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: Mock Structure Must Match Implementation; Mock All Keys Used by Component Under Test
  origin: unknown
  backed_by: incident
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: RPC RETURNS TABLE must include all fields the frontend needs
  origin: unknown
  backed_by: incident
  date: 2026-03-26
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: eslint.config.js
  locator: no-restricted-syntax, cast to never
  origin: unknown
  backed_by: stated
```
