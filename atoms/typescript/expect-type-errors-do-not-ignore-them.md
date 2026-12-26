---
number: 404
id: typescript/expect-type-errors-do-not-ignore-them
title: Use `@ts-expect-error`, never `@ts-ignore`
kind: rule
summary: Where a type error must be suppressed, use `@ts-expect-error` with a reason; it fails when the error is gone, so the workaround is removed.
scope: stack
applies_to: [typescript]
tags: [types, lint, comments]
params: {}
requires: []
conflicts:
  - typescript/no-type-error-suppression-at-all
related:
  - code/every-exception-carries-its-reason
  - typescript/no-any-in-typescript
enforced_by: []
status: draft
---

## Rule

When a type error cannot be fixed, suppress it with `// @ts-expect-error: <reason>`, never with
`@ts-ignore`.

## Why

`@ts-ignore` stays for good, and hides any new error that later appears on the line.
`@ts-expect-error` becomes an error itself once the line is clean, so the compiler says when to
remove it.

## Further reading

- [TypeScript 3.9 release notes](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-3-9.html): when to pick
  `ts-expect-error`, and the cases for `ts-ignore`, such as an upgrade between two compiler versions.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: 'TypeScript Comments: @ts-expect-error vs @ts-ignore'
  origin: unknown
  backed_by: stated
```
