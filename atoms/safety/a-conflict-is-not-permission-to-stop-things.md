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
  - safety/check-before-resetting-shared-state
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

A process that you started yourself in this session is yours to stop, once its process id or container
name shows that it is the same one. If you are not sure, ask.

## Why

What holds the port is usually the user's own server or another session's. Killing it to free the
port, or quietly starting a second app elsewhere, solves the agent's problem by creating one for
someone else.

## Notes

Added in review (2026-12-27), not in the source: the exception for a process the agent started itself.

## In other rule sets

- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-polish/references/run.md#L53): "never kill it or launch past it"
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/howto-preview-a-frontend.md#L30) (part): "if something holds it, it exits 4"
- [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/docs/technical/architecture.md#L118) (part): "Do not restart or trust it"
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/references/checkpoints.md#L468) (opposite): kill the stale process on the port, or use another port.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Docker, "A port-3000 bind error is not permission…" and "If multiple servers exist…"
  origin: unknown
  backed_by: stated
```
