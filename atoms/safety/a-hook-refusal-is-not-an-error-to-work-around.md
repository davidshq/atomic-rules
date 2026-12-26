---
number: 221
id: safety/a-hook-refusal-is-not-an-error-to-work-around
title: A hook's refusal is not an error to work around
kind: rule
summary: When a hook or a permission refuses an action, do what its message says; do not look for another route to the same end.
scope: universal
applies_to: []
tags: [hooks, permissions]
params: {}
requires: []
conflicts: []
related:
  - meta/guard-messages-say-what-to-do-instead
enforced_by: []
status: draft
---

## Rule

When a hook or a permission check refuses an action, treat the refusal as the rule speaking. Read its
message and do what it says. Do not retry with other flags, another tool or a script that does the
same thing. If the message does not fit the case, stop and tell the user.

## Why

A refusal looks like any failed command, and an agent's habit with a failed command is to find another
way. Here the other way is the breach the hook exists to stop.

## Variants

A second source allows one sanctioned retry for a sandbox refusal: when connecting to the Docker socket
is denied, rerun the same command once with the execution tool's elevated permission. Do not reach for
another container or route. If that also fails, report the blocker and continue only with checks that
do not need it.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: Explicit Human Rules, rule 1, last bullet
  origin: unknown
  backed_by: stated
  date: 2026-10-31
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Docker, "If Docker reports permission denied…"
  origin: unknown
  backed_by: stated
```
