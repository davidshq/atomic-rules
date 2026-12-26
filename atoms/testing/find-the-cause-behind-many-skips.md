---
number: 285
id: testing/find-the-cause-behind-many-skips
title: Find the cause behind many skips
kind: rule
summary: When many tests are skipped in one run, group them by reason before calling the run green; one failed sign-in or missing setting usually explains most.
scope: universal
applies_to: []
tags: [e2e, skips]
params: {}
requires: []
conflicts: []
related:
  - testing/record-only-the-coverage-actually-run
  - testing/skip-and-say-so-when-the-test-service-is-missing
enforced_by: []
status: draft
---

## Rule

Read the number of skipped tests in each run. If it is higher than expected, list the skips with
their reasons and group them: sign-in failed, account lacks a role, data missing. Fix the shared
cause, or name the group as expected and say why. Report the number with the result.

## Why

A skipped test does not fail, so a run in which the sign-in broke looks green while nothing behind
the sign-in was tested.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/dev/TESTING.md
  locator: 'E2E skips: pragmatic triage'
  origin: unknown
  backed_by: incident
```
