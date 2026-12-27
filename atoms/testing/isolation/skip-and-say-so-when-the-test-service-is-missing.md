---
number: 337
id: testing/skip-and-say-so-when-the-test-service-is-missing
title: Skip and say so when the test service is missing
kind: rule
summary: When a test needs a database or service that is not configured, skip it and tell the user; never look for another instance to point it at.
scope: universal
applies_to: []
tags: [databases, environment, honesty]
params: {}
requires: []
conflicts: []
related:
  - safety/name-the-production-database-even-when-it-is-local
  - testing/environment-failure-is-not-a-product-failure
  - testing/unit-tests-run-with-the-network-off
enforced_by: []
status: draft
---

## Rule

When a test needs a database or another service and no test instance of it is configured, let the
test skip and tell the user that it was skipped and why. Do not look for some other instance to
point it at, and do not set environment variables only to make a skipped test run.

The exception is the CI job that provides the service: there, a missing service fails the run. Set a
variable in that job, such as `REQUIRE_TEST_DB=1`, that turns the skip into a failure.

## Why

A skipped test reads to an agent as a problem to fix, and the nearest connection string that makes
it run is often the real one. A skip costs a missing result. The wrong database costs the data.

## Notes

Added in review (2026-12-23), not in the source: the CI job that fails instead of skipping.

## Further reading

- [GitHub: PostgreSQL service containers](https://docs.github.com/en/actions/tutorials/use-containerized-services/create-postgresql-service-containers):
  giving a CI job a database of its own.

## In other rule sets

- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/workflows/add-tests.md#L273) (part)

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/rules/database-safety-local.mdc
  locator: Database safety, rule 4
  origin: unknown
  backed_by: incident
  date: 2026-04-06
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: CLAUDE.md
  locator: Database safety, rule 4
  origin: unknown
  backed_by: incident
  date: 2026-04-06
```
