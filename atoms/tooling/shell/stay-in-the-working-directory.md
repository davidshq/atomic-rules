---
number: 370
id: tooling/stay-in-the-working-directory
title: Never leave the shell parked in another directory
kind: rule
summary: Work in other trees with git -C, absolute paths or a subshell; a stray cd retargets every later relative command, the user's own included.
scope: universal
applies_to: []
tags: [shell, working-directory, repos]
params: {}
requires: []
conflicts: []
related:
  - review/review-the-session-repo
  - docs/records-live-in-the-repo-they-describe
enforced_by: []
status: draft
---

## Rule

- Your shell's working directory persists between calls, and in some tools it is shared with the
  commands the user runs from the chat. Do not leave it anywhere but the directory the session opened in.
- Work in another tree without moving: `git -C <path> ...`, absolute paths, or a subshell
  `( cd <path> && ... )`, which returns whether it succeeds or fails. If you must `cd`, `cd` back in the
  same call.
- Before reporting on "the repo", or on output of a command the user ran, confirm which tree you are in.

## Why

A moved working directory silently retargets every later relative command, the user's own included.
Output from the wrong tree looks perfectly normal.

## Seen in practice

A deploy ended with a `cd` into a neighboring repo to append a log entry. The user's next `git pull`
answered "Already up to date" from that neighbor, and the agent reported the app repo unchanged on the
strength of it.

## Further reading

- [git](https://git-scm.com/docs/git): `-C <path>` runs as if git was started in that folder.

## In other rule sets

- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/RELEASE-NOTES.md#L179) (part), in release notes:
  "run the helpers by absolute path from your working tree"
- [steipete/agent-scripts](https://github.com/steipete/agent-scripts/blob/f96095604b87c0541e02d8652237a6d79481a9a6/skills/nano-banana-pro/SKILL.md#L12) (part), in an image skill: "do NOT cd to the skill directory first"

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/stay-in-the-primary-working-directory.mdc
  locator: whole rule
  origin: unknown
  backed_by: incident
  date: 2026-09-19
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: stay-in-the-primary-working-directory entry
  origin: unknown
  backed_by: incident
```
