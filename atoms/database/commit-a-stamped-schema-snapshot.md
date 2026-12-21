---
id: database/commit-a-stamped-schema-snapshot
title: Commit a stamped snapshot of the effective schema
kind: pattern
summary: Commit a generated dump of the current schema, stamped with the migrations it was built from, so agents read what is live and staleness is cheap to detect.
scope: universal
applies_to: []
tags: [schema, migrations, generated]
params: {}
requires: []
conflicts: []
related:
  - database/migrations-harden-when-another-database-runs-them
  - code/account-for-every-live-sibling-when-changing-a-rule
  - testing/drift-checks-read-both-sides
  - docs/generated-numbers-never-by-hand
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: scripts/dump-current-schema.sh
    locator: header comment
    origin: unknown
    backed_by: stated
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/supabase-patterns.mdc
    locator: copy live bodies sentence
    origin: unknown
    backed_by: stated
---

## Rule

- Keep a generated, read-only dump of the database's effective schema in the repo, with an index of its
  objects. It is never a way to change the schema; migrations remain the only write path. Nobody edits it
  by hand.
- Record in the snapshot which migrations it was built from. A push-hook check compares that record with
  the migration files: a pure file comparison, milliseconds, no database. CI regenerates the snapshot
  from a fresh database and fails if the committed copy differs.
- Commit the regenerated snapshot with the migration that changed it.
- To see a function's or table's current definition, read the snapshot, not the migration history.

## Why

Migration history is append-only, so searching it returns every past version of a definition with no sign
of which one is live. Agents copying an old body from history reintroduce removed code. A snapshot answers
"what does the database look like now" directly, and the stamp makes it cheap to know whether to trust it.
