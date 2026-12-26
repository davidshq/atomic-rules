---
number: 86
id: code/show-an-example-beside-a-directional-comparison
title: Put a worked example beside a comparison that can be read backwards
kind: rule
summary: Where a comparison's direction is easy to invert, such as versions or ranges, add a one-line comment with concrete values and the expected result.
scope: universal
applies_to: []
tags: [comments, readability]
params: {}
requires: []
conflicts: []
related:
  - code/written-to-be-read-once
enforced_by: []
status: draft
---

## Rule

When a filter or a predicate compares two values whose order is easy to turn around (a required
version against the user's version, a start against an end, the result of a compare function against
zero), write a comment beside it with real values and the outcome: `-- compare('15.0', '17.0') <= 0:
needs 15, has 17, so compatible`. Add a test with the same values that runs the real comparison, not
a mock of it.

## Why

An inverted comparison is valid code and looks right. A reader checks the logic they expect to see,
while an example with numbers can be checked by reading it.

## Seen in practice

A filter meant to show apps that run on the user's system showed the ones that do not. The unit
tests mocked the database call, so none of them could notice.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: Semantic direction of comparison operators matters
  origin: unknown
  backed_by: incident
  date: 2026-03-26
```
