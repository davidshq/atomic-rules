---
number: 314
id: testing/no-ts-and-tsx-tests-of-the-same-name
title: No .ts and .tsx test files of the same name side by side
kind: rule
summary: Never create `foo.test.tsx` beside `foo.test.ts`; the resolver takes the `.ts` file, and the other is hidden from the compiler and the linter.
scope: stack
applies_to: [typescript]
tags: [naming, silent-failures]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

Before creating `foo.test.ts` or `foo.test.tsx`, list the files of that name in the folder. If the
other one exists, add your tests to it or choose another name. Never keep both.

## Why

When two files differ only in extension, many TypeScript setups resolve `.ts` before `.tsx` and
leave the other out of the program. It is then neither type-checked nor linted, and nothing says so.

## Notes

Confirmed in review (2026-12-23) with TypeScript 7.1 and an `include` pattern: a type error in
`foo.test.tsx` was not reported while `foo.test.ts` existed.

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/testing-standards.mdc
  locator: Test organization, second bullet
  origin: unknown
  backed_by: stated
```
