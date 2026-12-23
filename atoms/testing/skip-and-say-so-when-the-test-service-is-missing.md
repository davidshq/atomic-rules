---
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

## Why

A skipped test reads to an agent as a problem to fix, and the nearest connection string that makes
it run is often the real one. A skip costs a missing result. The wrong database costs the data.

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
