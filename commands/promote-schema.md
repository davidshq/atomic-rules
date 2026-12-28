---
number: 109
id: commands/promote-schema
title: Promote a schema change to production
kind: command
summary: Back up and verify, state what each migration does to existing rows, push only the commit CI passed, then compare the live counts with the backup.
scope: universal
applies_to: []
tags: [database, migrations, deployment, backup, data-loss]
params:
  backup_command: the command that backs up the production database
  push_command: the command that applies migrations to production, with a dry run by default
requires: []
conflicts: []
related:
  - postgres/one-lock-per-migration
  - skills/verify-backup
  - safety/promote-only-a-tip-ci-passed
  - safety/change-one-production-setting
  - tooling/expected-findings-allowlist
  - workflow/fix-forward-ask-before-rollback
enforced_by: []
status: draft
---

## Steps

Start only when the user has asked for this promotion. Do the steps in order, and skip none because
the change looks small.

1. **Back up.** Run `{{backup_command}}`, then look at the files on disk: present, not empty, with
   the expected number of records. An exit code of 0 is not enough. Note where the backup is.
2. **Say what happens to existing data.** List the pending migrations and give each one's class in
   chat. Say "no data loss: adds only" as well, because silence reads as "not checked". Count rows in
   the production database; local or seed counts do not transfer.
   - **Adds only:** a new table, function or nullable column, a replaced function with the same
     signature, a widened constraint.
   - **Changes rows:** an `UPDATE`, `DELETE` or backfill that runs when the migration is applied. Count
     the affected rows with the same condition, and say the number. An `UPDATE` inside a function body
     does not count: it runs only when the function is called.
   - **Can fail on existing rows:** a new NOT NULL, UNIQUE, CHECK or foreign-key constraint. Count the
     rows that violate it, and say the number. If there are any, fix them first.
   - **Destroys something:** a dropped table, column or constraint, a truncate, a narrowed type. Name
     what is lost, and get the user's explicit yes.
   - **Blocks the app while it runs:** a new index, a changed column type or a constraint check on a large
     table that is in use. Say how large the table is. Use the database's way of doing it without blocking,
     if it has one, or agree on a quiet time. This can apply on top of another class.
3. **Check the commit.** The commit you promote is the one CI passed. If anything was added since,
   run CI again.
4. **Do a dry run.** `{{push_command}}` must list exactly the migrations from step 2. If it lists
   others, stop.
5. **Apply.** For a change that adds something, apply it first, then release the code that needs it from
   the same commit. For one that removes or renames something, first release code that no longer uses
   the old name, and apply the change in a later promotion: the old code keeps running until the release
   is done.
6. **Compare.** Count the rows in the main tables again and compare them with the backup. If there
   is a difference you cannot explain, stop, tell the user, and propose the restore.
7. **Report** the commit, the migrations, the backup's location and the counts before and after.

Never rebuild or reset a production database, and never go around the push command.

## Why

Every step covers for a different failure: the backup for a mistake, the statement for a surprise,
CI for the code, the dry run for the wrong target, and the count for all of them. Together they take
minutes; a restore takes the day. A verified backup lets you recover from data loss, but does not tell you
that a migration causes it.

## Variants

The source wraps the push in a script that refuses to run without a verified backup folder.

## Notes

Added here, not in the source: the user's yes at the start, and proposing the restore instead of
starting it.

Added in review (2026-12-23), not in the source: the order for a change that removes or renames
something.

Added in review (2026-12-25), not in the source: "can fail on existing rows" in step 2.

Merged in review (2026-12-26): `database/classify-each-migration-before-promoting` was folded into this
atom, which gave step 2 its details.

Added in review (2026-12-27), not in the source: "blocks the app while it runs" in step 2.

## Further reading

- [GitLab, avoiding downtime in
  migrations](https://docs.gitlab.com/development/database/avoiding_downtime_in_migrations/): drops a
  column over three releases, because running processes still expect it.
- [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html): the general pattern, also known
  as expand and contract.

## In other rule sets

- [addyosmani/agent-skills](../research/126488--addyosmani--agent-skills--2026-12-23.md) (part): "Add, move over, then remove a column"
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/sql.md#L4) (part), in a review guide for SQL:
  "removes production data, with no archive, backfill, or down-migration"
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-code-review/references/personas/data-migration-reviewer.md#L54) (part): "rename/drop before all code paths stop reading"

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/skills/production-cloud-promotion/SKILL.md
  locator: Phase 1 to Phase 4; Final checklist
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/commands/backup.md
  locator: whole command
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/skills/production-cloud-promotion/SKILL.md
  locator: Phase 2, data-loss review
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/production-cloud-promotion.mdc
  locator: classify sentence
  origin: unknown
  backed_by: stated
```
