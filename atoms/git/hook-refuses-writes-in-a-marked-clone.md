---
number: 146
id: git/hook-refuses-writes-in-a-marked-clone
title: A tracked hook refuses commits in a clone marked read-only
kind: guard
summary: Tracked pre-commit and pre-push hooks refuse when a per-clone git config flag marks it read-only; unmarked clones pass, and the machine is never guessed.
scope: universal
applies_to: []
tags: [hooks, enforcement]
params: {}
requires: []
conflicts: []
related:
  - safety/one-writable-checkout-per-branch
  - safety/refuse-writes-to-read-only-paths
  - meta/guard-messages-say-what-to-do-instead
enforced_by: []
status: draft
---

## Check

- The pre-commit and pre-push hooks, tracked in the repo, call a small guard script first.
- The guard reads a per-clone flag (`git config <project>.readonlyclone true`, set once by a helper
  script after cloning). With the flag set it refuses, printing where writes belong, which commands the
  clone exists for, and how to unset the flag. With the flag absent it exits 0 at once.
- It fails open on purpose. It never tries to detect which machine it is on, because a test that guesses
  wrong blocks legitimate commits, which is worse than a missing guard.
- `--no-verify` remains the deliberate exception.

## Why

A written rule can be in context and still not stop a write in the wrong clone. A hook that refuses
does.

## Seen in practice

The rule was in context throughout one session, and fifteen edits still landed on the wrong machine.

## Notes

The first attempt put the hook in `.git/hooks` and pointed `core.hooksPath` at it. That was untracked,
so it existed on one machine only, and the hook manager's install step reset the setting on every
dependency install. A tracked hook plus a per-clone flag survives both.

The source adds a second layer for agents: the helper also writes permission denies for file edits in
that clone into its local agent settings. That blocks the edit itself, which a git hook cannot, but it
does not stop a shell redirect, so the hook stays as the backstop.

## Further reading

- [githooks](https://git-scm.com/docs/githooks): where Git looks for hooks, `core.hooksPath`, and that `--no-verify` bypasses
  the pre-commit hook.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: scripts/host-clone-guard.sh
  locator: whole file
  origin: unknown
  backed_by: incident
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: app/.husky/pre-commit
  locator: first line
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: edit-in-the-vm-not-the-host entry, hook paragraph
  origin: unknown
  backed_by: incident
```
