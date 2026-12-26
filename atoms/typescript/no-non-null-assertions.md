---
number: 407
id: typescript/no-non-null-assertions
title: No non-null assertions
kind: rule
summary: Do not write `value!` to silence the compiler; rearrange the check so the type narrows, or use a type guard, and turn the lint rule on.
scope: stack
applies_to: [typescript]
tags: [types, null]
params: {}
requires: []
conflicts: []
related:
  - typescript/no-any-in-typescript
  - typescript/expect-type-errors-do-not-ignore-them
enforced_by: []
status: draft
---

## Rule

Do not use the non-null assertion (`user!.name`). When you know that a value is present and the
compiler does not, move the check so that the type narrows, store the checked value in a constant,
or write a type guard. Turn on `@typescript-eslint/no-non-null-assertion`.

## Why

The assertion is a promise that nothing checks. It is often true when it is written. When a change
in another file makes it false, the compiler has been told not to say so.

## Further reading

- [typescript-eslint, no-non-null-assertion](https://typescript-eslint.io/rules/no-non-null-assertion/):
  an assertion is often a sign that the code is not fully type-safe.

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Avoid non-null assertions
  origin: unknown
  backed_by: stated
```
