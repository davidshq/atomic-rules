---
number: 234
id: safety/name-the-production-database
title: Name the production database, even when it is local
kind: rule
summary: State by name which database is production; never run a test suite against it, and check the connection variables before any test command.
scope: universal
applies_to: []
tags: [databases, testing, production, data-loss]
params:
  production_database: the name of the production database
requires: []
conflicts: []
related:
  - testing/verify-the-test-environment
  - testing/skip-and-say-so-when-the-test-service-is-missing
enforced_by:
  - safety/destructive-test-helpers-check-the-database-name
status: draft
---

## Rule

The production database is `{{production_database}}`. Treat it as production wherever it runs,
including on this machine.

- Never run a test suite, a truncate or a reset against it.
- Do not load the environment file that holds its credentials into a shell that will then run tests.
  Use the development environment file, or set the test connection explicitly.
- Before a test command that can open a database, print the database name and host from the
  connection variables, without the password, and confirm that they name a test database. If one
  does not, stop and ask.
- Do not infer that a database is disposable from its host, its role or its password. Only its name
  on the list of test databases says so.

## Why

An agent takes a database on the local machine for a development copy, because that is what it
usually is. Test suites that clean up by truncating tables then destroy real data in seconds, and no
review step stands between the command and the loss.

## Seen in practice

An agent nearly ran an end-to-end suite that truncates every table against the production database.
The database was local, and its login looked like one for development, so the agent had assumed it
was a development copy.

## Notes

Changed from the source: it says to echo the connection variables. A connection URL holds the
password, so this atom prints only the name and host.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/verification-loop/SKILL.md#L39):
  "If the test configuration points at a shared or production database or API, stop and"

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/rules/database-safety-local.mdc
  locator: Database safety, rules 1, 2, 3 and 5
  origin: unknown
  backed_by: incident
  date: 2026-04-06
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: CLAUDE.md
  locator: Database safety
  origin: unknown
  backed_by: incident
  date: 2026-04-06
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/testing-standards.mdc
  locator: Vitest without RTL, second bullet
  origin: unknown
  backed_by: stated
```
