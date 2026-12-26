---
number: 109
id: database/promote-a-schema-change-to-production
title: Promote a schema change to production
kind: procedure
summary: Back up and verify, state what each migration does to existing rows, push only the commit CI passed, then compare the live counts with the backup.
scope: universal
applies_to: []
tags: [migrations, deployment, backup]
params:
  backup_command: the command that backs up the production database
  push_command: the command that applies migrations to production, with a dry run by default
requires: []
conflicts: []
related:
  - database/classify-each-migration-before-promoting
  - safety/verify-the-backup-on-disk-before-a-production-change
  - safety/promote-only-a-tip-ci-passed
  - safety/change-one-production-setting-not-the-whole-config
  - tooling/gate-on-an-allowlist-of-expected-findings
  - workflow/fix-forward-ask-before-rollback
enforced_by: []
status: draft
---

## Steps

Start only when the user has asked for this promotion. Do the steps in order, and skip none because
the change looks small.

1. **Back up.** Run `{{backup_command}}`, then look at the files on disk: present, not empty, with
   the expected number of records. An exit code of 0 is not enough. Note where the backup is.
2. **Say what happens to existing data.** For each pending migration state one of: adds only,
   changes rows (with the number of rows, counted in production), can fail on existing rows, such as
   a new NOT NULL or UNIQUE constraint (with the number of rows that violate it, counted in
   production; if there are any, fix them first), or destroys something (name it, and get the user's
   explicit yes).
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
minutes; a restore takes the day.

## Variants

The source wraps the push in a script that refuses to run without a verified backup folder.

## Notes

Added here, not in the source: the user's yes at the start, and proposing the restore instead of
starting it.

Added in review (2026-12-23), not in the source: the order for a change that removes or renames
something.

Added in review (2026-12-25), not in the source: "can fail on existing rows" in step 2, as in
`database/classify-each-migration-before-promoting`.

## Further reading

- [GitLab, avoiding downtime in
  migrations](https://docs.gitlab.com/development/database/avoiding_downtime_in_migrations/): drops a
  column over three releases, because running processes still expect it.
- [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html): the general pattern, also known
  as expand and contract.

## In other rule sets

- [addyosmani/agent-skills](../../research/126488--addyosmani--agent-skills--2026-12-23.md)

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
```
