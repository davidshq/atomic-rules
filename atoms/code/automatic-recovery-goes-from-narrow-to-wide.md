---
number: 24
id: code/automatic-recovery-goes-from-narrow-to-wide
title: Automatic recovery goes from narrow to wide
kind: rule
summary: A program that repairs things by itself first logs, then fixes only the broken part, and touches everything only as a last step that can be turned off.
scope: universal
applies_to: []
tags: [recovery, monitoring]
params: {}
requires: []
conflicts: []
related:
  - code/limit-how-often-recovery-acts
  - code/a-check-that-could-not-run-is-not-a-failure
enforced_by: []
status: draft
---

## Rule

A program that repairs a service by itself counts failures in a row and goes up one step at a time:

1. log the failure;
2. repair only the part that failed;
3. restart everything.

A success resets the count. An action that also interrupts healthy parts is never the default for an
early step: put it last, or behind a setting that is off.

## Why

Many failures pass on their own, and a full restart interrupts every user of the parts that still
work. The repair is then worse than the fault.

## Seen in practice

A monitor's second step reloaded the whole service and dropped every connection. It was turned off
by default once the repair of a single connection worked.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/adr/0003-tiered-recovery-system.md
  locator: Decision
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/ISSUES_AND_TECH_DECISIONS.md
  locator: Tiered recovery (log → surgical xfrm → full restart)
  origin: unknown
  backed_by: incident
```
