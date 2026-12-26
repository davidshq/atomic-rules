---
number: 377
id: tooling/open-pull-requests-through-the-gate-script
title: Open pull requests through the gate script
kind: rule
summary: Open pull requests with the project's wrapper, which runs the local integration gate first; never the bare create command.
scope: universal
applies_to: []
tags: [pull-requests, ci, gates]
params:
  pr_command: the project's script that runs the gate and then creates the pull request
requires: []
conflicts: []
related:
  - git/commit-only-on-an-explicit-request
  - testing/run-the-commit-hook-checks-before-handing-over
enforced_by: []
status: draft
---

## Rule

- When the user has asked for a pull request, open it with {{pr_command}}, never the bare
  `gh pr create`. The wrapper checks the local stack and runs the integration gate, and creates the pull
  request only if they pass. If the gate fails, fix it first.
- Use the wrapper's documented escape for documentation-only changes, and say in chat that you used it.
- This project rule wins over a user-level habit of calling `gh pr create`.

## Why

Where branch pushes do not run CI, the first integration signal would otherwise be a red pull request.

## Seen in practice

A user-level rule kept overriding the project's, so the last bullet was added to say which one wins.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/pr-creation-gate.mdc
  locator: whole rule
  origin: unknown
  backed_by: incident
  date: 2026-07-21
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: pr-creation-gate entry
  origin: unknown
  backed_by: incident
```
