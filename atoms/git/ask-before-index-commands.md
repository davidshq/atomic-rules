---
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
related: [git/user-owns-the-index]
enforced_by: []
status: draft
sources:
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

The written rule was broken, so the decision was moved to the user. Asking, not refusing, keeps the
cases where the user does want the agent to stage.

## Notes

Known limits: the hook reads the command's text, so a command that only mentions a staging command
(a `grep "git add"`, an `echo`) is asked about too; and `git commit <path>`, which stages the path, is
not caught.
