---
number: 105
id: database/migrations-are-immutable-once-created
title: A migration file is immutable once it exists
kind: rule
summary: Never edit an existing migration file, not even for a typo; put every correction in a new migration.
scope: personal
applies_to: []
tags: [migrations, schema]
params: {}
requires: []
conflicts:
  - database/migrations-harden-when-another-database-runs-them
related:
  - workflow/fix-forward-ask-before-rollback
enforced_by: []
status: draft
---

## Rule

Never edit a migration file that already exists: not to fix it, optimize it or correct a typo. Write
a new migration that makes the change, named for what it fixes, with a comment that says why it is
needed.

The one exception is a file you created in this session that you are certain no database has run,
your local one included. When in doubt, write a new file.

## Why

Migration tools record which files have run and do not run them again. An edited file leaves every
database that already ran it behind, without an error. A rule without conditions needs no judgment
about who has run what.

## Notes

`personal`, because it is the stricter of two defensible answers.
`database/migrations-harden-when-another-database-runs-them` lets a file be edited until another
database has run it, which keeps the history shorter and asks for more judgment.

## Further reading

- [Flyway, versioned
  migrations](https://documentation.red-gate.com/flyway/flyway-concepts/migrations/versioned-migrations):
  each runs exactly once, and a checksum detects a later change. It asks for a new migration only once
  the old one has reached a permanent environment, which is less strict than this rule.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/database-migrations/SKILL.md#L26) (part)

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/supabase-standards.mdc
  locator: SQL Migrations, Migration Immutability
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/rules/ai-local-standards.mdc
  locator: Migrations (CRITICAL)
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: CLAUDE.md
  locator: Before You Start, Migrations
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Never Modify Applied Migrations
  origin: unknown
  backed_by: stated
```
