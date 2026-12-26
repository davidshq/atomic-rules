---
number: 47
id: code/guard-clauses
title: 'Guard clauses: handle special cases first and return early'
kind: rule
summary: Check for invalid input and special cases at the top of a function and return or throw there, so the main path is not nested.
scope: universal
applies_to: []
tags: [readability, functions]
params: {}
requires: []
conflicts: []
related:
  - code/name-a-condition-that-is-not-obvious
enforced_by: []
status: draft
---

## Rule

Begin a function with the cases it cannot or need not handle: missing input, nothing to do, not
allowed. Return or throw in each. The main work follows at the first level of indentation, without
an `else`.

## Why

In nested conditions the reader has to keep every open condition in mind, and the error handling
ends up far from the check it belongs to.

## Further reading

- [Replace nested conditional with guard clauses](https://refactoring.guru/replace-nested-conditional-with-guard-clauses):
  the same change as a refactoring, step by step.

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Return/throw early from functions
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_PATTERNS.md
  locator: 'Pattern: Early Returns and Guard Clauses'
  origin: unknown
  backed_by: stated
```
