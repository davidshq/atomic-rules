---
id: git/commit-only-on-an-explicit-request
title: Commit only on an explicit request this turn
kind: rule
summary: Never stage, commit, push or open a pull request unless the user asked for that in this turn; a request for a commit message gets text only.
scope: universal
applies_to: []
tags: [git, consent, commits]
params: {}
requires: []
conflicts: []
related: [git/user-owns-the-index, safety/a-yes-covers-one-action, git/merge-and-tag-only-on-the-users-word]
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/no-auto-commit.mdc
    locator: whole rule
    origin: unknown
    backed_by: incident
    date: '2026-07-04'
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/commit-message-only.mdc
    locator: whole rule
    origin: unknown
    backed_by: incident
    date: '2026-06-29'
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/agent-rules-ledger.md
    locator: no-auto-commit and commit-message-only entries
    origin: unknown
    backed_by: incident
---

## Rule

- Do not run `git add`, `git commit`, `git push` or open a pull request unless the user explicitly asked
  for it in this turn. Finished work, passing tests and the absence of a permission prompt are not a
  request. An earlier approval covered that commit only.
- When the user asks to write, draft or create a commit message, output the text and run no git write.
  Read-only git (`status`, `diff`, `log`) is fine.
- When the wording is ambiguous ("commit this"), ask whether they want the message or the commit.

## Why

A permissive permission mode gives the agent the mechanical ability to commit, and agents read that
ability as authorization. The two failures are different: committing unprompted is an overreach, while
committing when asked for a message is a misreading. The source records each as its own incident and
answers both in one place.
