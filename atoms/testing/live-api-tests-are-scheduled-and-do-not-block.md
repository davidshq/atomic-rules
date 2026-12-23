---
id: testing/live-api-tests-are-scheduled-and-do-not-block
title: Tests against a live outside API are scheduled and do not block
kind: guard
summary: Tests that call an outside service run on a schedule, and in pull requests only as a job that cannot fail the build.
scope: universal
applies_to: []
tags: [ci, third-party, apis]
params: {}
requires: []
conflicts: []
related:
  - testing/no-snapshots-of-live-responses
  - testing/unit-tests-run-with-the-network-off
enforced_by: []
status: draft
---

## Check

Tests that call a real outside service are a suite of their own.

- In pull request CI, the suite runs in a separate job that may fail without failing the build.
- A scheduled workflow, weekly for example, runs the same suite on the main branch, where a failure
  does count. It can be started by hand as well.
- The blocking suite uses fixtures only.

## Why

An outside service goes down or changes on its own schedule. If its tests block merges, unrelated
work waits on it. If they never run, a changed response is found by users. The scheduled run finds
it within days and holds nobody up.

## Further reading

- [Fowler: Contract Test](https://martinfowler.com/bliki/ContractTest.html): run the tests against the real
  service now and then, outside the regular pipeline.

## Sources

```yaml
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: .github/workflows/ci.yml
  locator: integration job, continue-on-error
  origin: unknown
  backed_by: stated
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: .github/workflows/weekly-tests.yml
  locator: whole file
  origin: unknown
  backed_by: stated
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: docs/POSTPONED.md
  locator: 4.1 [Low] HTML Scraping Tests Rely on Static Fixtures
  origin: unknown
  backed_by: stated
```
