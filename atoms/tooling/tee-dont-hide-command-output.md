---
id: tooling/tee-dont-hide-command-output
title: Keep command output where the user can see it
kind: rule
summary: Let command output stream in a terminal the user can open; capture with tee, never a log only the agent reads; chat gets the conclusion, not the log.
scope: universal
applies_to: []
tags: [shell, output, transparency]
params: {}
requires: []
conflicts: []
related: [testing/read-the-log-never-rerun-to-read, tooling/detach-multi-hour-jobs-from-the-agent-shell]
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/terminal-output-preference.mdc
    locator: whole rule
    origin: unknown
    backed_by: stated
    date: '2026-06-29'
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/terminal-output-preference-details.mdc
    locator: first paragraph
    origin: unknown
    backed_by: stated
---

## Rule

- Run commands so their output reaches a terminal the user can watch.
- To keep a log, use `tee`, so the same stream stays visible. Do not redirect output to a file only the
  agent reads.
- In chat, give the conclusion and the lines that matter, not a pasted log.

## Why

Output hidden in an agent-only file leaves the user unable to check what happened, and a log pasted
into chat buries the answer. With `tee` you get both: a file the agent can read without rerunning, and a
stream the user can follow.
