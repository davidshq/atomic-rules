---
id: typescript/no-type-error-suppression-at-all
title: No suppression of type errors at all
kind: rule
summary: Use neither `@ts-ignore`, `@ts-expect-error` nor `@ts-nocheck`; a type error usually points at a larger problem, and that is what to fix.
scope: stack
applies_to: [typescript]
tags: [types, lint]
params: {}
requires: []
conflicts:
  - typescript/expect-type-errors-do-not-ignore-them
related:
  - typescript/no-any-in-typescript
enforced_by: []
status: draft
---

## Rule

Do not silence a type error with `@ts-ignore`, `@ts-expect-error` or `@ts-nocheck`. Find what the
error comes from, such as a wrong type further up or a missing declaration, and fix that.

## Why

A single compiler error is often the visible end of a larger mistake. Silencing it at the place
where it shows leaves the mistake for the next caller.

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Avoid using `@ts-ignore`
  origin: unknown
  backed_by: stated
```
