---
number: 526
id: safety/ask-before-a-destructive-command
title: Ask before a command that destroys something
kind: rule
summary: Before a command that deletes or overwrites what cannot be rebuilt, show the exact command and what it would remove, and wait for a yes.
scope: universal
applies_to: []
tags: [permissions, data-loss, deletion]
params: {}
requires: []
conflicts: []
related:
  - safety/a-yes-covers-one-action
  - safety/check-the-path-before-a-recursive-delete
  - safety/never-discard-changes-you-did-not-make
  - safety/name-the-production-database
enforced_by: []
status: draft
---

## Rule

Before you run a command that destroys something you cannot rebuild, show the user the exact command and
what it would remove, and wait for a yes. This holds whatever runs it: a shell, a script, a migration or a
database tool. It covers:

- deleting files or folders that you did not create in this session;
- `DELETE`, `DROP` and `TRUNCATE`, and an `UPDATE` that overwrites many rows;
- a reset of a database, a cache that holds the only copy, or a volume;
- `git push --force`, a deleted remote branch, `git reset --hard`, `git clean` and rewritten history;
- deleting cloud resources, containers or their storage.

For rows, count them first with the same condition, and look at what depends on them, such as rows that a
cascade would delete too. Show the statement, the count and what you found. For files, list them, or use the
command's dry run. If the command or the count changes after the yes, ask again.

A request for a result, such as "clean up the old accounts", is not a yes to the command. A user who wrote
the exact command has said yes to it, but still tell them first if it would remove more than they seem to
expect.

You need not ask about what you made yourself in this session, a temporary folder of your own, or build
output that one command rebuilds.

## Why

These commands take a second and have no undo. The user who asked for a clean-up pictured certain things
going, and only the list and the count show whether the command removes those or more.

## Variants

The source also has a hook that asks before such commands in a shell. It says itself that the hook does not
see a database tool, or SQL in a file, so the rule is needed beside it.

## Sources

```yaml
- repo: garrytan/gstack
  commit: 7759d3ca1944
  path: careful/SKILL.md.tmpl
  locator: '"SQL that deletes rows: always ask first"; What the hook checks'
  origin: unknown
  backed_by: stated
```
