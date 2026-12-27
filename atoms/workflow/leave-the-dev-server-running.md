---
number: 478
id: workflow/leave-the-dev-server-running
title: Leave the dev server running
kind: rule
summary: Check whether the dev server is up and reuse it; start it without asking when needed; never stop it unless the user asks, and restart it only when idle.
scope: universal
applies_to: []
tags: [dev-environment, servers]
params:
  start_command: the command that starts the dev server in the background
requires: []
conflicts: []
related:
  - tooling/run-commands-in-the-existing-dev-container
  - safety/a-conflict-is-not-permission-to-stop-things
enforced_by: []
status: draft
---

## Rule

- Before starting the dev server, check whether it is already running (the container's state, and
  what is listening on its port). Reuse a running server.
- If it is stopped and the task needs it, start it with `{{start_command}}` without asking. Use a form
  that runs in the background, not one that attaches to the server's terminal. Never run the startup
  command again just to run a command or a test.
- Do not stop the dev server unless the user explicitly asks. Leave it running across tasks.
- You may restart it, but first wait for any test or command running in it to finish; a restart kills
  them.

The same goes for any other long-lived instance the project keeps, such as a comparison server: leave
it running after use.

The same holds for a local database stack: apply new migrations incrementally while iterating, and keep
a full reset for before a merge, a change to the seed data, or suspected drift.

## Why

The user works against the same server, in a browser or another terminal. Stopping it interrupts them,
and starting a second copy causes port clashes and confusion about which one is serving. Asking
before every start costs a round trip for a step that is always wanted.

## Notes

The source's commit that added "do not stop the environment" was written by a maintainer, which is the
`user` origin here.

## In other rule sets

- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/references/checkpoints.md#L470)
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/skill/reference/generate.md#L37)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/gan-generator.md#L31) (part)
- [kentcdodds/kcd-skills](https://github.com/kentcdodds/kcd-skills/blob/b970f8e8c325c8c37b176696fe4e8f55da630c7b/skills/autopilot/references/verification.md#L46) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: General Configuration / Execution, startup bullets; Docker, "Check before starting Docker"
  origin: user
  backed_by: stated
  date: 2026-05-28
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .agents/skills/branch-ui-diff/SKILL.md
  locator: steps 1 and 7
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: AGENTS.md
  locator: Golden rules, leave local Supabase running
  origin: unknown
  backed_by: stated
```
