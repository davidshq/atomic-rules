---
number: 106
id: database/migrations-harden-when-another-database-runs-them
title: A migration hardens once another database has run it
kind: rule
summary: Edit a migration freely until it reaches a database nobody can rebuild or another machine runs it; after that, fix forward with a new file.
scope: universal
applies_to: []
tags: [migrations, schema, history]
params: {}
requires: []
conflicts:
  - database/migrations-are-immutable-once-created
related:
  - database/migration-comments-state-the-decision
  - workflow/fix-forward-ask-before-rollback
  - database/commit-a-stamped-schema-snapshot
  - tooling/forward-only-gate-from-a-watermark
enforced_by: []
status: draft
---

## Rule

- A migration file becomes immutable when it first reaches a database nobody can rebuild (the first push
  to production or any shared environment), or when a merge puts it on another person's or machine's
  migration run. After that, change the schema only with a new migration.
- Before that moment, a migration applied only to your own local database on an unmerged branch may be
  edited in place. Then rebuild the local database from scratch: the incremental "apply pending" command
  will not re-run a version it has already recorded, so the edit would silently not apply.
- Comment-only edits change no SQL, and are safe at any time only if the migration tool does not
  checksum applied files. Tools that do (Flyway, sqlx and others) reject an edited file on every
  database that ran it: treat comments there as hardened too.

## Why

Tools record applied versions, so editing a file after another database ran it does not update that
database: the schemas drift apart. Read too strictly ("never edit once applied anywhere"), the rule pushes
a typo fix from ten minutes ago into a new file and bloats the history the rule exists to keep readable;
read too loosely, it invites editing files others have run. Naming the hardening moment fixes both.

## Notes

Added in review (2026-12-21), not in the source: the limit on comment-only edits for tools that
checksum applied files.

## Further reading

- [Flyway, versioned
  migrations](https://documentation.red-gate.com/flyway/flyway-concepts/migrations/versioned-migrations):
  do not change a migration once it has been applied to a permanent downstream environment.
- [Rails Guides, migrations](https://guides.rubyonrails.org/active_record_migrations.html): editing a
  migration that is already committed is not a good idea in general.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/database-migrations/SKILL.md#L26)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/skills/supabase-migration/SKILL.md
  locator: Migrations are immutable
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: supabase-migration immutability scope entry
  origin: unknown
  backed_by: incident
  date: 2026-09-02
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/adr/0044-immutable-migrations-fix-forward.md
  locator: Decision
  origin: unknown
  backed_by: stated
```
