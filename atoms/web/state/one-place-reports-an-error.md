---
number: 442
id: web/one-place-reports-an-error
title: One place reports an error
kind: rule
summary: If the shared request wrapper already shows an error to the user, a caller adds no message of its own, except in place of the wrapper's.
scope: stack
applies_to: [web]
tags: [errors, notifications]
params: {}
requires: []
conflicts: []
related:
  - code/users-see-a-plain-message-not-the-raw-error
  - code/errors-keep-their-cause-and-are-never-swallowed
  - code/report-a-repeated-problem-once
enforced_by: []
status: draft
---

## Rule

Decide which layer shows errors, normally the shared wrapper around requests. Before you add an
error message to a call, look whether the wrapper shows one already. To give a better message for
one known error, catch that error before it reaches the wrapper, and let the others through.

## Why

Two notices for one failure look like two failures, and they often say different things.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/TANSTACK_BEST_PRACTICES.md
  locator: Avoid duplicate error toasts (`withErrorHandling` + `onError`)
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Avoid Duplicate Error Notifications
  origin: unknown
  backed_by: stated
```
