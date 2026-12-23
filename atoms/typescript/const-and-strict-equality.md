---
id: typescript/const-and-strict-equality
title: const by default, strict equality always
kind: rule
summary: Declare with `const`, with `let` only for a value that is reassigned, never `var`; compare with `===` and `!==`; let the linter enforce both.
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
- Compare with `===` and `!==`, never with `==` or `!=`.
- Turn on the lint rules `prefer-const`, `no-var` and `eqeqeq`, so that nobody has to remember this.

## Why

`const` tells the reader that the value stays the same. `==` converts its operands first, so `0 ==
''` is true.

## Notes

The names of the lint rules were added in extraction.

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Avoid using `var` to declare variables; Use strict equality checks; Prefer modern JavaScript/TypeScript syntax
  origin: unknown
  backed_by: stated
```
