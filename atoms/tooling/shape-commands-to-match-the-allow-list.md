---
number: 391
id: tooling/shape-commands-to-match-the-allow-list
title: Shape commands to match the approved permission rule
kind: rule
summary: When a permission rule approves commands by prefix, write commands so they match it, putting options after the approved prefix rather than before it.
scope: stack
applies_to: [claude-code]
tags: [permissions, shell]
params: {}
requires: []
conflicts: []
related:
  - tooling/run-commands-in-the-existing-dev-container
enforced_by: []
status: draft
---

## Rule

When the project's permission settings approve a command by its prefix, write each command so that it
starts with that prefix exactly. Put options the prefix does not include after it, in a form the tool
accepts there.

For example, with `docker compose exec app` approved, set environment variables as
`docker compose exec app env KEY=value <command>`, not `docker compose exec -e KEY=value app
<command>`, which no longer matches.

## Why

A command that does the same thing but does not match the approved pattern raises a permission prompt
the user has already answered, and interrupts them for nothing.

## Further reading

- [Permissions](https://code.claude.com/docs/en/permissions): how Claude Code matches commands. A rule
  for `docker exec` approves whatever runs inside, so name the inner command in it.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Docker, "Keep app immediately after docker compose exec"
  origin: unknown
  backed_by: stated
```
