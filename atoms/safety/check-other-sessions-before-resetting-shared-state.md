---
id: safety/check-other-sessions-before-resetting-shared-state
title: Check for other sessions before resetting shared state
kind: rule
summary: Before resetting a resource other sessions may use (a database copy, a comparison server, a worktree), check for active sessions and ask.
scope: universal
applies_to: []
tags: [concurrency, multi-agent, shared-resources]
params: {}
requires: []
conflicts: []
related:
  - safety/a-conflict-is-not-permission-to-stop-things
  - tooling/one-isolated-browser-per-agent-session
  - testing/compare-versions-side-by-side-not-in-place
  - tooling/no-pipe-before-and-and-when-the-next-step-mutates
  - safety/never-discard-changes-you-did-not-make
enforced_by: []
status: draft
sources:
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: .agents/skills/branch-ui-diff/SKILL.md
    locator: Concurrency guardrail; step 5; When not to use this
    origin: unknown
    backed_by: stated
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: docs/screenshot_review.md
    locator: Branch comparison workflow, last paragraph
    origin: unknown
    backed_by: stated
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/no-vm-mutation-without-permission.mdc
    locator: whole rule
    origin: unknown
    backed_by: incident
    date: 2026-08-23
---

## Rule

Some resources on the machine are shared between sessions: a comparison server, its database copy, a
worktree checked out at a baseline. Before an action that replaces or resets one (syncing the database,
switching the ref, resetting local edits), check for other active agent sessions on the machine. If one
might be using the resource, ask the user first, or wait.

Do not reset or switch a baseline while someone else's uncommitted baseline is loaded in it.

This extends to any change in an environment whose uncommitted work exists only there, such as a VM
with no shared folder that parallel sessions use. Read-only inspection is always fine. Any change
(reset, checkout, stash, clean, pull, rebase, file write, database reset) needs the user's yes in this
turn. If the environment looks stale or dirty, say so and stop; do not fix it.

## Why

The reset is invisible to the other session: its next screenshot or test runs against different code or
data, and its results are wrong without any error.

## Variants

The source checks the list of running agent sessions (`ListAgents` in Claude Code) before syncing the
comparison instance's database.
