---
number: 220
id: safety/a-conflict-is-not-permission-to-stop-things
title: A taken port is not permission to stop things
kind: rule
summary: When a port is taken or several servers are running, find out exactly what holds it and report it; do not stop, retry or start another instance.
scope: universal
applies_to: []
tags: [servers, ports, dev-environment]
params: {}
requires: []
conflicts: []
related:
  - workflow/leave-the-dev-server-running
  - safety/check-other-sessions-before-resetting-shared-state
enforced_by: []
status: draft
---

## Rule

When starting something fails because its port is in use, or you find several servers where you
expected one:

- identify exactly what holds the port or which servers exist (process or container names);
- report that to the user, and ask before stopping any of them;
- do not stop the holder, do not retry in a loop, and do not start a throwaway instance on another
  port to get around it.

## Why

What holds the port is usually the user's own server or another session's. Killing it to free the
port, or quietly starting a second app elsewhere, solves the agent's problem by creating one for
someone else.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Docker, "A port-3000 bind error is not permission…" and "If multiple servers exist…"
  origin: unknown
  backed_by: stated
```
