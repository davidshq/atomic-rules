---
id: code/limit-how-often-recovery-acts
title: Limit how often automatic recovery acts
kind: rule
summary: Cap automatic repairs per time window and set a minimum gap between them, but keep checking and logging while the repairs are held back.
scope: universal
applies_to: []
tags: [recovery, monitoring, rate-limit]
params: {}
requires: []
conflicts: []
related:
  - code/automatic-recovery-goes-from-narrow-to-wide
enforced_by: []
status: draft
---

## Rule

Give each kind of automatic repair (a restart, a reset) a maximum number per time window and a
minimum time between two of them. Keep the times in a file, so that a new run of the program knows
them.

The limit holds back the repair only. The checks go on, and the log says that a repair was due and
why it was not done.

## Why

A repair that does not help is otherwise repeated for as long as the fault lasts, and the service
never gets the time to come up.

## Seen in practice

An early version stopped all monitoring for 15 minutes after a restart. Failures in that time were
noticed late, so the pause was replaced by a limit on the repair alone.

## Further reading

- [Pod lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/): Kubernetes waits
  longer before each further restart, and resets the wait after a stretch without a failure.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/adr/0008-rate-limiting-and-cooldown-periods.md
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
