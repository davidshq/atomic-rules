---
number: 139
id: git/ask-before-index-commands
title: Ask the user before a command that touches the index
kind: guard
summary: A pre-tool hook on shell tools that raises the permission prompt for commands that stage, stash or reset.
scope: stack
applies_to: [claude-code]
tags: [hooks, staging]
params: {}
requires: []
conflicts: []
related:
  - git/user-owns-the-index
enforced_by: []
status: draft
---

## Check

A `PreToolUse` hook, matched on `Bash|PowerShell`, reads the command. When it holds `git add`,
`git stash`, `git reset`, `git rm --cached`, `git restore --staged`, or `git commit` with `-a`, `-am`
or `--all` (also after `git -C <path>`), the hook exits 0 and prints:

```json
{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask",
  "permissionDecisionReason": "This command stages, stashes or resets, which is the user's. Allow it only if you asked for it for this command."}}
```

Claude Code then shows the user its permission prompt for that one call.

## Why

A written rule holds only when the agent recalls it. Asking, not refusing, moves the decision to the
user and keeps the cases where the user does want the agent to stage.

## Seen in practice

The written rule alone was broken, so the decision was moved to the user.

## Variants

Without a script: `ask` permission rules in the Claude Code settings, such as
`"ask": ["Bash(git add *)", "Bash(git stash *)", "Bash(git reset *)"]`. They match the command from its
start, so they miss a form like `git -C <path> add`, which the hook catches.

## Notes

Known limits: the hook reads the command's text, so a command that only mentions a staging command
(a `grep "git add"`, an `echo`) is asked about too; and `git commit <path>`, which stages the path, is
not caught.

Added in review (2026-12-22), not in the source: the first sentence of the Why. Added on
2026-12-23: the variant.

## Further reading

- [Claude Code, hooks](https://code.claude.com/docs/en/hooks): `PreToolUse` and `permissionDecision`.
- [Claude Code, permissions](https://code.claude.com/docs/en/permissions): `ask` rules, and how a
  pattern for a shell command is matched.

## In other rule sets

- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/careful/SKILL.md#L30) (part)
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/misc/git-guardrails-claude-code/SKILL.md#L1) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: tools/hooks/guard_tool.py
  locator: STAGING, check_staging
  origin: unknown
  backed_by: incident
  date: 2026-12-06
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: .claude/settings.json
  locator: hooks.PreToolUse
  origin: unknown
  backed_by: stated
```
