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

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/test-driven-development/SKILL.md#L248)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/mybatis-patterns/SKILL.md#L352)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/integration-testing/SKILL.md#L21)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-test-browser/references/route-and-report.md#L27) (part)
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/tdd/mocking.md#L6) (part)

## Sources

```yaml
- repo: davidshq/mac-curate
  commit: fad532efef24
  path: docs/TEST_SUITE_REVIEW.md
  locator: Headline; Edit (weak / over-mocked); Notes
  origin: unknown
  backed_by: incident
```
