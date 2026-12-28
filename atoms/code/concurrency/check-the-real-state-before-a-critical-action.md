---
number: 30
id: code/check-the-real-state-before-a-critical-action
title: Check the real state before a critical action
kind: rule
summary: Before an action with consequences, read the actual state, not a cached one; and when an operation fails, check whether its goal is already met.
scope: universal
applies_to: []
tags: [state, caching, races, toctou]
params: {}
requires: []
conflicts: []
related:
  - code/derive-the-state-do-not-keep-a-second-ledger
  - code/avoid-race-conditions
enforced_by: []
status: draft
---

## Rule

- A stored or cached state is fine for a log line or for speed. Before you restart, skip, delete or
  repair something because of it, read the actual state again.
- When an operation fails, look at the actual state before you report an error. Stopping a process
  that has just ended by itself is a success. Not being allowed to stop one that still runs is an
  error.

## Why

The state can change between the moment it was stored and the moment it is used. A decision on the
stored value repairs what is healthy, or leaves broken what could be repaired.

## Seen in practice

A monitor skipped its repair because the stored state said that the network was down, after the
network had come back. A stop command failed whenever the process ended between the check and the
signal.

## Further reading

- [CWE-367](https://cwe.mitre.org/data/definitions/367.html): the weakness in which the state changes
  between the check and the use.

## In other rule sets

- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/skills/openspec-explore/references/create-change.md#L5): "Before any retry, check what the action already did."
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/spec/sections/gate-and-file.md#L428): "before any worktree operation. If state diverged"
- [steipete/agent-scripts](https://github.com/steipete/agent-scripts/blob/f96095604b87c0541e02d8652237a6d79481a9a6/skills/github-cache-hygiene/SKILL.md#L64) (part): "checking final current state before a maintainer action"

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: lesson 25, Always Re-Check Critical State; lesson 15, Handle Race Conditions in Process Management Operations
  origin: unknown
  backed_by: incident
```
