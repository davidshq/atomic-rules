---
number: 230
id: safety/destructive-test-helpers-check-the-database-name
title: Destructive test helpers check the database name first
kind: guard
summary: A test helper that truncates or resets refuses any database whose name is not on a test-name allowlist, checked on connecting and again before the wipe.
scope: universal
applies_to: []
tags: [databases, testing, production, data-loss, allowlists]
params:
  safe_name_pattern: a pattern that only test database names match
requires: []
conflicts: []
related:
  - meta/a-guard-has-tests-and-listed-limits
enforced_by: []
status: draft
---

## Check

Every test helper that truncates, drops or resets data refuses to run unless the database name
matches an allowlist pattern, `{{safe_name_pattern}}`. It is an allowlist: an unknown name is
refused.

- The check runs twice: on the configured URL, before a connection is opened, and on the server's
  own answer (`SELECT current_database()`), in the same session, right before the destructive
  statement.
- The error names the database it refused and the pattern it expects.
- Unit tests cover the check itself, with production-like names that must be refused.

## Why

A written rule depends on the agent having read it and applying it at the right moment. This check
holds when the environment is misconfigured, when a person runs the suite, and when the agent
forgets. Checking the server's answer as well as the URL catches a connection that was redirected or
a pool that was opened elsewhere.

## Seen in practice

The source added this after an agent nearly ran a truncating suite against its production database.
It calls the check the main protection, and the written rule only a backstop.

## Notes

A substring pattern has gaps: a name such as `latest_orders` contains `test_` and would pass
a search for it. Anchor the marker to the start or the end of the name where you can. A database
role without the TRUNCATE privilege on production is a stronger layer.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/verification-loop/SKILL.md#L39) (part)

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: tests/helpers/pg-integration-env.ts
  locator: TEST_SAFE_DB_NAME_PATTERN and truncatePublicTablesExceptMigrations
  origin: unknown
  backed_by: incident
  date: 2026-04-06
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: tests/e2e/helpers/pg-e2e-db.ts
  locator: TEST_SAFE_DB_NAME_PATTERN
  origin: unknown
  backed_by: incident
  date: 2026-04-06
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: tests/unit/pg-integration-env-guard.test.ts
  locator: whole file
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-curate
  commit: fad532efef24
  path: docs/TESTING.md
  locator: PostgreSQL integration (`server/integration/*.pg.test.ts`)
  origin: unknown
  backed_by: stated
```
