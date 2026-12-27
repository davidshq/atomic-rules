---
number: 65
id: code/only-tools-the-target-machine-has
title: Use only what the target machine has
kind: rule
summary: Code for a constrained machine uses only the tools installed there; do not add or suggest a runtime or utility, and check each command before planning on it.
scope: universal
applies_to: []
tags: [dependencies, platforms]
params:
  target: the machine or platform the code runs on
  available_tools: the tools that are there
  excluded_tools: common tools that are not there and will not be added
requires: []
conflicts: []
related:
  - tooling/one-runtime-version-everywhere
enforced_by: []
status: draft
---

## Rule

This code runs on {{target}}, which has only {{available_tools}}. Use nothing else. Do not add or
suggest {{excluded_tools}}. When a plan or a design relies on a command, first confirm that it
exists there, in the version that is installed. If you are not sure, assume the smallest
environment.

## Why

The development machine has everything, so a script that needs one more tool works there and passes
its tests, and fails only on the target.

## Variants

The source targets a network router. Available: a shell, `grep`, `awk` and the core utilities.
Excluded: Python, `jq` and Node.

## In other rule sets

- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/agents/gsd-phase-researcher.md#L720) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/no-new-dependencies.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: openspec/config.yaml
  locator: rules.design, first and last items
  origin: unknown
  backed_by: stated
```
