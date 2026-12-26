---
number: 343
id: testing/test-ids-change-with-the-interface
title: Test ids change with the interface
kind: rule
summary: 'Test ids are a contract between the app and its browser tests: name them by feature, and change both sides in the same pull request.'
scope: stack
applies_to: [web]
tags: [e2e, selectors]
params: {}
requires: []
conflicts: []
related:
  - testing/prepare-browser-tests-through-the-api
  - testing/update-every-test-of-changed-behavior
enforced_by: []
status: draft
---

## Rule

Before you rename, move or remove an element that has a test id, search the browser tests for the
id. Update the tests in the same pull request. Name ids by feature and role, such as
`sign-in-button`, not by position or style.

## Why

Nothing in the compiler connects the two sides. A lost id shows up later as a timeout in a slow
suite, far from the change that caused it.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/dev/TESTING.md
  locator: E2E test IDs and flaky tests
  origin: unknown
  backed_by: stated
```
