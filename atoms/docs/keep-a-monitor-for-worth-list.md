---
number: 124
id: docs/keep-a-monitor-for-worth-list
title: Keep deferred bets with their flip criteria
kind: rule
summary: Record each deliberately deferred option with its baseline and when to revisit it; agents refresh the metrics and raise it in chat, never adopt it.
scope: universal
applies_to: []
tags: [decisions, deferral, planning]
params:
  monitor_list: the file that lists deliberately deferred options
requires: []
conflicts: []
related:
  - docs/keep-a-not-doing-list
  - docs/keep-a-dated-decision-log
enforced_by: []
status: draft
---

## Rule

Keep a list of things the project has chosen not to do *yet*, in {{monitor_list}}. Each entry holds:

- the stance (not now, hybrid only, ...) and the baseline: what was true when the choice was made;
- why not now, in short;
- **raise when**: concrete, observable criteria that would flip the decision;
- what to propose if raised;
- current metrics, updated in place, and observed signals, appended only for a raise or a change to the
  bar.

Agents working near an entry refresh its metrics and say so. When the criteria look met, they stop and
ask the user in chat. They do not adopt the option, start a design for it, or chip away at it as
backlog. When declining a related approach, they cite the entry.

## Why

A deferred option sits between a refusal and a backlog item, and without its own list it drifts into one
or the other: adopted quietly because an agent was nearby, or forgotten until its moment has passed.
Written criteria turn "maybe later" into something an agent can check.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/todo/MONITOR-FOR-WORTH.md
  locator: preamble, agent duties and entry template
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/monitor-for-worth.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
  date: 2026-08-02
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: monitor-for-worth entry
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/adr/0022-phase-1-detection-deferred.md
  locator: Future Consideration
  origin: unknown
  backed_by: stated
```
