---
id: testing/prepare-browser-tests-through-the-api
title: Prepare browser tests through the API
kind: rule
summary: In a browser test, create the data through the API and use the interface only for what the test is about; find elements by a stable attribute.
scope: stack
applies_to: [web]
tags: [e2e, setup, flaky-tests]
params: {}
requires: []
conflicts: []
related:
  - testing/tests-on-shared-data-clean-up-after-themselves
  - testing/wait-on-state-and-freeze-the-clock
enforced_by: []
status: draft
---

## Rule

- Create the users, records and settings a browser test needs by calling the API or the database,
  not by clicking through forms.
- Use the interface for the one flow under test.
- Find elements by an attribute kept for tests, or by role and label, not by CSS class or position.
- Run with one fixed time zone, UTC.

## Why

Each click in the setup is slow and can fail for a reason that has nothing to do with the test. A
changed form then breaks fifty tests that only passed through it.

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: TESTING.md
  locator: Functional tests, Guidelines, third bullet
  origin: unknown
  backed_by: stated
```
