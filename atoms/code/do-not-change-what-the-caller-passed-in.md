---
id: code/do-not-change-what-the-caller-passed-in
title: Do not change what the caller passed in
kind: rule
summary: A function returns a new value and leaves its arguments as they were; if it must change one, its name says so.
scope: universal
applies_to: []
tags: [functions, state]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

Do not reassign a parameter, set a field on an object you were given, or add to a list you were
given. Make a copy with the change and return it. Where changing in place is needed for speed, let
the name and the documentation say that it does.

## Why

The caller still holds the object, and so may others. A change made inside a function shows up in
places that never called it.

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Avoid mutability and state
  origin: unknown
  backed_by: stated
```
