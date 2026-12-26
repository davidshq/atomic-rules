---
number: 292
id: testing/heavy-runs-off-the-workstation
title: Heavy runs go off the workstation
kind: rule
summary: Run a whole suite on a separate machine or runner, not on the machine the user is working at; ask first if it cannot be done there.
scope: universal
applies_to: []
tags: [test-runs, runners]
params:
  heavy_run: what counts as a heavy run here
  runner: where heavy runs go, and the command that sends them there
requires: []
conflicts: []
related:
  - safety/no-runs-that-interrupt-the-user
  - testing/large-runs-once-at-the-end-of-a-change
enforced_by: []
status: draft
---

## Rule

A heavy run ({{heavy_run}}) goes on {{runner}}, not on the machine the user is working at. If the run
cannot be done there, ask the user first. What stays on the user's machine: targeted tests, the quick
suite, and a few cases named one by one.

## Why

A heavy run takes the cores, the disk and sometimes the screen of whatever machine it runs on. On a
separate runner it costs the user nothing while they work.

## Variants

The source counts as heavy: a whole suite, a whole family of verification programs, or more than about
20 programs. Its runner is a local VM, reached by a flag of its check tool. Browser-driven runs follow
the same rule.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/testing.md
  locator: '"Large runs go in the suites VM, not on the host"'
  origin: user
  backed_by: stated
  date: 2026-11-05
```
