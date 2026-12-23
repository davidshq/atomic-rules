---
id: code/name-a-condition-that-is-not-obvious
title: Name a condition that is not obvious
kind: rule
summary: Put a compound condition or a regular expression in a variable or function whose name says what it means; never nest one ternary in another.
scope: universal
applies_to: []
tags: [readability, conditions]
params: {}
requires: []
conflicts: []
related:
  - code/handle-the-exceptions-first-and-return
enforced_by: []
status: draft
---

## Rule

- Give a condition with more than one part a name, `const canRetry = ...`, or make it a small
  function. The same goes for a regular expression.
- Use the ternary operator for one simple choice. Never put one inside another; use `if` or a lookup
  table.

## Why

A name says what the condition is for, which the condition itself does not. The named part can also
be tested alone.

## Further reading

- [no-nested-ternary](https://eslint.org/docs/latest/rules/no-nested-ternary): the lint rule for the
  second bullet, with examples.

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Use descriptive conditions; Name regular expressions; Use ternary operators only for small, simple code
  origin: unknown
  backed_by: stated
```
