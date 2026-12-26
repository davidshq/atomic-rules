---
number: 249
id: safety/verify-the-backup-on-disk-before-a-production-change
title: Verify the backup on disk before a production change
kind: procedure
summary: Before a risky production change, run the backup yourself, check the files exist and are not empty, then compare row counts after the change.
scope: universal
applies_to: []
tags: [backup, production, verification]
params: {}
requires: []
conflicts: []
related:
  - database/classify-each-migration-before-promoting
  - safety/promote-only-a-tip-ci-passed
enforced_by: []
status: draft
---

## Steps

1. Run the backup script yourself when it can run unattended. Do not hand it to the user.
2. Check the result on disk, not only the exit code: the run folder exists, each dump file is present and
   non-empty, each export file has the expected shape and record count. An empty export after a zero
   exit is a failed backup. Now and then, and before a change that destroys data, restore it into a
   scratch database: only that proves the backup can be used.
3. Record where the backup is. Keep it out of git.
4. After the change, compare live row counts against the backup. A mismatch you cannot explain means
   stop, tell the user and propose the restore, not "probably fine". Do not start a restore yourself: it
   discards everything written since the backup.

Better still, make the push command refuse to run without a verified backup folder.

## Why

A backup step handed to a person is the step that gets skipped, and an exit code says nothing about
whether the files hold anything. The comparison afterwards is the only check that the change did what
the classification said it would.

## Variants

Another source applies this to a two-way sync: before a change that can delete, back up both sides,
an export from the service and a copy of the local data.

## Notes

Corrected in review (2026-12-23): the last step said to restore at once. Added in review, not in the
source: the trial restore.

## Further reading

- [Google SRE book, data integrity](https://sre.google/sre-book/data-integrity/): nobody wants backups,
  people want restores; a real backup is one that can be loaded back.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/skills/production-cloud-promotion/SKILL.md
  locator: Phase 1 and Phase 4
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/commands/backup.md
  locator: step 4
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: production-cloud-promotion entry
  origin: unknown
  backed_by: stated
- repo: davidshq/bookmarks-raindrop-sync
  commit: 620a3829816c
  path: AGENTS.md
  locator: Before any destructive sync change
  origin: unknown
  backed_by: stated
```
