---
number: 110
id: database/write-and-check-a-migration
title: Write a migration and check it from an empty database
kind: procedure
summary: Write the change as a new file, apply it while drafting, then replay the whole chain, test the access rules and regenerate what depends on it.
scope: universal
applies_to: []
tags: [migrations, schema]
params:
  apply_command: the command that applies pending migrations locally
  replay_command: the command that rebuilds the local database from all migrations and the seed data
  access_test_command: the command that tests who may read and write what
  generate_command: the command that regenerates the types and the schema snapshot
requires: []
conflicts: []
related:
  - database/migrations-are-immutable-once-created
  - database/migrations-harden-when-another-database-runs-them
  - postgres/one-lock-target-per-migration-file
  - database/commit-a-stamped-schema-snapshot
  - database/find-every-function-that-checks-a-rule
  - database/promote-a-schema-change-to-production
  - docs/never-hand-edit-generated-files
enforced_by: []
status: draft
---

## Steps

1. Look up the current definition of everything you will change in the schema snapshot or the live
   local database. Do not piece it together from old migration files.
2. Add a new file whose timestamp sorts after the latest one, with a name that says what it does.
   Never put a fix into a migration that other databases have already run.
3. While drafting, apply it with `{{apply_command}}`, which keeps your local test data. If it fails
   halfway, rebuild with `{{replay_command}}`. Edit a file that has already run on your machine only if
   the project's rules allow it, and then rebuild too; a recorded version does not run again.
4. Test access as each role, including one that should be refused: `{{access_test_command}}`.
5. Before the merge, run `{{replay_command}}` once. It proves that the whole chain works on an empty
   database and that the seed data still fits, for example after a new required column.
6. Run `{{generate_command}}`, and commit its output with the migration. Then fix the code and the
   test data that the new types break.
7. If a public table, view or function changed, update the document that says what outside callers
   may rely on.

Rebuild only a local database that nobody else is using.

## Why

A migration that applies to the database it was drafted on can still fail on an empty one, or run
and leave a table that nobody may read. Each step checks something the one before it cannot see.

## Variants

One source allows edits to a migration that has run only on the author's own machine, followed by a
rebuild. Another forbids any edit once the file exists.

## Notes

Corrected in review (2026-12-26): step 3 took for granted that a file that has run locally may be
edited, which `database/migrations-are-immutable-once-created` forbids.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/deprecation-and-migration/SKILL.md#L192) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/skills/supabase-migration/SKILL.md
  locator: Migration Workflow; Migration Checklist
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/rules/project-local-standards.mdc
  locator: Database Changes
  origin: unknown
  backed_by: stated
```
