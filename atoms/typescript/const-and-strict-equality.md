---
number: 402
id: typescript/const-and-strict-equality
title: const by default, strict equality always
kind: rule
summary: Declare with `const`, with `let` only for a value that is reassigned, never `var`; compare with `===`, except `== null`; let the linter enforce both.
scope: stack
applies_to: [typescript, javascript]
tags: [syntax, lint]
params: {}
requires: []
conflicts: []
related:
  - code/style-from-config-then-guidelines-then-code
enforced_by: []
status: draft
---

## Rule

- Declare with `const`. Use `let` only when the variable is reassigned. Never use `var`.
- Compare with `===` and `!==`, never with `==` or `!=`. One exception: `x == null` is true for both
  `null` and `undefined`, and may be used to check for either.
- Do not convert existing code that the task does not change.
- Turn on the lint rules `prefer-const`, `no-var` and `eqeqeq` (with `{ "null": "ignore" }` for the
  exception), so that nobody has to remember this.

## Why

`const` tells the reader that the value stays the same. `==` converts its operands first, so `0 ==
''` is true.

## Notes

The names of the lint rules were added in extraction.

Added in review (2026-12-23), not in the source: the exception for `== null`.

Added in review (2026-12-23), not in the source: the bullet on existing code. In a trial, three of three
runs with this rule also rewrote a function that the task had only asked them to keep.

## Further reading

- [Google TypeScript Style Guide](https://google.github.io/styleguide/tsguide.html): `===` and `!==` everywhere, except in comparisons with `null`.
- [ESLint, eqeqeq](https://eslint.org/docs/latest/rules/eqeqeq): why the strict operators are safer, and
  the `null` option.

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Avoid using `var` to declare variables; Use strict equality checks; Prefer modern JavaScript/TypeScript syntax
  origin: unknown
  backed_by: stated
```
