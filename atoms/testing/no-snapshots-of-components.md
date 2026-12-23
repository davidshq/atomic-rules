---
id: testing/no-snapshots-of-components
title: No snapshots of whole components
kind: rule
summary: Do not snapshot a rendered component; assert the text, roles and behavior that matter, and keep snapshots for small data structures.
scope: stack
applies_to: [react, vue]
tags: [snapshots, ui]
params: {}
requires: []
conflicts: []
related:
  - testing/no-snapshots-of-live-responses
  - testing/golden-files-change-only-on-purpose
enforced_by: []
status: draft
---

## Rule

Do not write a snapshot test of a rendered component. Find elements the way a user would, by role,
label or text, and assert what matters about them. A snapshot is fine for a small data structure
with a stable form.

## Why

A component snapshot grows to hundreds of lines and changes with every edit. People then update it
without reading it, and it no longer tests anything.

## Further reading

- [Jest: Snapshot Testing](https://jestjs.io/docs/snapshot-testing): keep snapshots short and focused, and look
  for the cause of a failure instead of regenerating.
- [Kent C. Dodds: Effective Snapshot Testing](https://kentcdodds.com/blog/effective-snapshot-testing): the
  arguments against them, and the cases where they help.

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: TESTING.md
  locator: Unit tests, Guidelines, first two bullets
  origin: unknown
  backed_by: stated
```
