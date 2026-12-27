---
number: 317
id: testing/prepare-browser-tests-through-the-api
title: Prepare browser tests through the API
kind: rule
summary: In a browser test, create the data through the API and use the interface only for what the test is about.
scope: stack
applies_to: [web]
tags: [e2e, setup, flaky-tests]
params: {}
requires: []
conflicts: []
related:
  - testing/find-elements-the-way-a-user-does
  - testing/tests-on-shared-data-clean-up-after-themselves
  - testing/wait-on-state-and-freeze-the-clock
enforced_by: []
status: draft
---

## Rule

- Create the users, records and settings a browser test needs by calling the API or the database,
  not by clicking through forms.
- Use the interface for the one flow under test.
- Run with one fixed time zone, UTC. Run the tests of pages that show or accept dates in a second zone as
  well, one behind UTC such as `America/New_York`: in UTC, a date that is off by a day looks right.

## Why

Each click in the setup is slow and can fail for a reason that has nothing to do with the test. A
changed form then breaks fifty tests that only passed through it.

## Notes

Added in review (2026-12-23), not in the source: the second time zone. Tested: `new Date("2026-12-23")`
shows as December 23 in UTC and as December 22 in New York.

Removed in review (2026-12-26): the source also says how to find elements, test attributes first. That
contradicted `testing/find-elements-the-way-a-user-does`, which now covers it alone.

## Further reading

- [Playwright: API testing](https://playwright.dev/docs/api-testing): preparing the server's state through the
  API before the page opens.
- [Cypress: best practices](https://docs.cypress.io/app/core-concepts/best-practices): sign in and set the state
  from code, not through the interface.

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: TESTING.md
  locator: Functional tests, Guidelines, third bullet
  origin: unknown
  backed_by: stated
```
