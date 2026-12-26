---
number: 394
id: tooling/stop-hook-checks-the-running-app
title: A stop hook checks that the app still loads
kind: guard
summary: When the agent finishes, a hook loads the running dev app; if the page is blank, it sends the agent one follow-up saying what failed and what to do.
scope: stack
applies_to: [cursor, web]
tags: [hooks, ui, dev-environment]
params: {}
requires: []
conflicts: []
related:
  - workflow/leave-the-dev-server-running
  - web/check-rendered-visibility-not-presence
enforced_by: []
status: draft
---

## Check

A hook on the agent's stop event runs a health check of the dev app that is already running: a cold
load in a browser, and a check that the page is not blank.

- If the app is not running, the hook does nothing. It never starts it.
- If the load is blank, the hook sends the agent a follow-up message with the check's output and the
  next steps: tell the user, reload or restart the dev server, and do not treat a one-off blank
  after a hot reload as a bug unless it lasts through a full reload.
- It fires at most once per conversation, and not when the user aborted the turn. The check has a
  timeout shorter than the hook's own.

## Why

An agent that edited the frontend stops when its tests pass, and a white screen is found by the
user. The stop event is the one moment the check costs nothing in between, and the limit of one
follow-up keeps a flaky check from holding the agent in a loop.

## Variants

The source is a Cursor `stop` hook with `loop_limit: 1` and a 60-second timeout, which answers with
a `followup_message`. Claude Code has a `Stop` hook that can send the agent back to work in a
similar way, with a different output format.

## Further reading

- [Hooks reference](https://code.claude.com/docs/en/hooks): `stop_hook_active` tells a Claude Code `Stop`
  hook that it already sent the agent back once.
- [Cursor hooks](https://cursor.com/docs/agent/hooks): `followup_message` and `loop_limit`.

## In other rule sets

- [Leonxlnx/taste-skill](../../../research/132901--Leonxlnx--taste-skill--2026-12-23.md)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/hooks.json
  locator: stop hook
  origin: unknown
  backed_by: stated
  date: 2026-07-18
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/hooks/check-web-dev-on-stop.sh
  locator: whole file
  origin: unknown
  backed_by: stated
  date: 2026-07-18
```
