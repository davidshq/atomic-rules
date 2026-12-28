---
number: 248
id: safety/try-writes-on-a-clone
title: Try writing commands on a clone of the live data first
kind: rule
summary: While finding out whether a command that writes does the right thing, run it on a clone of the live data; ask before the result goes into the real one.
scope: universal
applies_to: []
tags: [data-loss, sandbox, approval]
params: {}
requires: []
conflicts: []
related:
  - safety/a-yes-covers-one-action
  - skills/verify-backup
  - safety/live-tests-use-only-the-test-account
enforced_by: []
status: draft
---

## Rule

While you are still finding out whether an operation that writes is right, do not run it on the live
data. Make a copy in a scratch folder (for a git repo, a clone), point the command at the copy, and
work there until the result is right.

- Commands that only read, and dry runs, may run on the live data. Use them to look around before
  you copy.
- Making the result in the copy needs no approval. Putting it into the live data does: show what
  would land, and ask.
- A copy protects only the data in it. Before you run the command, check whether it also sends e-mail, calls
  an outside service or pushes to a remote. Turn that off or point it at a test account; if you cannot, ask
  first.
- When the data is a git repo, hand the finished work over as commits pulled from the clone instead
  of doing it again.
- At the end, check that the live data is unchanged, or name exactly what landed, and say so.

## Why

Approval to perform an operation is not approval to find out whether it works. A trial run on the
live data leaves the user with a change they did not choose and have to undo. A clone takes seconds,
and nothing done in it is lost.

## Variants

The source is a tool that commits into a store of collected files. Its commands take an option that
names the store, so the same command runs on the clone or on the real one.

## Notes

Added in review (2026-12-27), not in the source: effects outside the copy.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/ruledex
  commit: a2caa6ddc7c8
  path: AGENTS.md
  locator: Never run a writing command against the live store
  origin: unknown
  backed_by: stated
  date: 2026-08-18
- repo: Eccentric-Quality-Solutions/ruledex
  commit: a2caa6ddc7c8
  path: .claude/skills/ruledex-sandbox-run/SKILL.md
  locator: opening; sections 1 to 3; Reporting
  origin: unknown
  backed_by: stated
```
