---
number: 268
id: testing/assert-rejections-so-they-cannot-pass-silently
title: Assert async errors so that the test cannot pass silently
kind: rule
summary: Test an expected async error with `rejects.toThrow`, never with assertions inside a bare catch block, which pass when nothing is thrown.
scope: stack
applies_to: [javascript, typescript]
tags: [async, unit-tests, silent-failures]
params: {}
requires: []
conflicts: []
related:
  - testing/prove-a-new-check-can-fail
enforced_by: []
status: draft
---

## Rule

To test that an async function fails, write `await expect(promise).rejects.toThrow("...")`. Do not
put the assertions in the `catch` of a `try`/`catch`. When the error needs more than one assertion,
declare the count first with `expect.assertions(n)`.

## Why

If the function stops throwing, the catch block never runs, no assertion is evaluated and the test
passes. It goes green at the moment the behavior it guards is lost.

## Notes

The API names are those of Vitest and Jest. The same trap exists in any language where the assertion
sits in the error handler.

## Further reading

- [Jest: testing asynchronous code](https://jestjs.io/docs/asynchronous): `.rejects`, `expect.assertions`, and
  why the promise must be awaited or returned.

## In other rule sets

- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/vitest/references/core-expect.md#L315) (part)
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/templates/codebase/testing.md#L413) (part)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: 'Async Error Tests: Never Use Bare try/catch for Assertions'
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/testing-standards.mdc
  locator: Vitest, async tests bullet
  origin: unknown
  backed_by: stated
```
