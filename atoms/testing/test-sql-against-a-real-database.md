---
number: 347
id: testing/test-sql-against-a-real-database
title: Test SQL against a real database
kind: rule
summary: Prove queries and transactions in a small suite that runs on a real test database; a test that mocks the database cannot find a wrong WHERE clause.
scope: universal
applies_to: []
tags: [database, mocking]
params: {}
requires: []
conflicts: []
related:
  - testing/mocks-match-the-real-shape
  - safety/destructive-test-helpers-check-the-database-name
  - testing/skip-and-say-so-when-the-test-service-is-missing
enforced_by: []
status: draft
---

## Rule

Test the code that builds SQL against a real test database: filters, sorting, paging, a transaction
that rolls back. Unit tests with a mocked database cover only the logic around the query.

Do not assert the text of a query or the order of the calls. When the database suite proves a
behavior, delete the mocked test that repeats it.

## Why

A mocked database accepts any SQL. The test then only says that the code sends what it sends. It
passes with a wrong condition or a missing transaction, and fails on every harmless rewrite.

## Further reading

- [Testcontainers](https://testcontainers.com/): throwaway databases for tests, in containers.

## Sources

```yaml
- repo: davidshq/mac-curate
  commit: fad532efef24
  path: docs/TEST_SUITE_REVIEW.md
  locator: Headline; Edit (weak / over-mocked); Notes
  origin: unknown
  backed_by: incident
```
