---
number: 221
id: safety/respect-hook-refusals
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

## In other rule sets

- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/claude-security/skills/attack-surface-analysis/SKILL.md#L53):
  "is not repeated in another spelling or through another tool"
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-work/references/execution-strategy.md#L49): "It does not reach the same result by another route"
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/.github/prompts/build-fix.prompt.md#L45) (part): "Never use `--no-verify` to skip hooks."
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/AGENTS.md#L10) (part): "Never bypass pre-commit hooks with `--no-verify`."
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/workflows/execute-plan.md#L258) (part): "Do NOT use `--no-verify` by default"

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
