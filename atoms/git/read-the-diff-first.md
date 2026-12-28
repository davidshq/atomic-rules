---
number: 153
id: git/read-the-diff-first
title: Read the diff before describing it
kind: rule
summary: Check what is staged in the same turn, and write a commit message or a review from the diff itself, never from file names, a diffstat or memory.
scope: universal
applies_to: []
tags: [commit-messages, review, staging]
params: {}
requires: []
conflicts: []
related:
  - writing/commit-messages-say-what-and-why
enforced_by: []
status: draft
---

## Rule

Before a commit message, a review of the staged changes, or any statement about what is staged, run
`git status --short` and `git diff --cached --stat` in that same turn. Never rely on an earlier listing,
a snapshot from the start of the session, or your memory of it.

Before writing a commit message or reviewing staged changes, read the diff itself: `git diff --cached`,
in pieces if it is long. A diffstat lists files and line counts only. If the diff is too long to read
in full, say which parts you read and which you did not.

Include staged renames and deletions. Do not infer what the commit holds from recent commit titles,
from the task you just finished or from changes that are not staged: the staged patch is what gets committed.

A commit message describes the staged changes only. If nothing is staged, say so instead of inventing
a message.

## Why

A message written from file names says "update specs". The diff says which behaviors changed, and that
is what a reader of the log needs. The user may commit, stage or unstage between turns, so what was staged
five minutes ago may not be what is staged now.

## Seen in practice

A message for eight staged spec files was written from the diffstat alone and came out vague. The diff
held a list of specific measured behaviors.

## Notes

Merged in review (2026-12-26): `git/check-the-index-each-turn` was folded into this
atom.

## Further reading

- [Google, writing good CL descriptions](https://google.github.io/eng-practices/review/developer/cl-descriptions.html): a description says what is changed and
  why, for readers who will not read the code.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/commit-reviewer.md#L52): "Re-read the drafted message against the diff"
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/qm/sandbox/skills/gstack-review/SKILL.md#L17): "read the whole diff and every untracked file before you comment"
- [kentcdodds/kcd-skills](../../research/93--kentcdodds--kcd-skills--2026-12-23.md): "A summary is made from the diff, not from memory"
- [earendil-works/pi](https://github.com/earendil-works/pi/blob/2792f475002666ecf0cc16ac97d1f8db976778cb/AGENTS.md#L93) (part): "run `git status` and verify you are only staging your files"
- [simonwillison/agentic-engineering-patterns](../../research/simonwillison--agentic-engineering-patterns--2026-12-23.md) (part): "Check descriptions that an agent wrote"

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/git.md
  locator: rule 13, "--stat is not the change"
  origin: user
  backed_by: incident
  date: 2026-11-09
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: General Configuration / Execution, "Commit messages must describe the staged patch"
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/commands/ccm.md
  locator: steps 1 and 2
  origin: unknown
  backed_by: stated
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/git.md
  locator: rule 13, first three bullets
  origin: user
  backed_by: stated
  date: 2026-11-09
```
