---
number: 51
id: code/limit-how-often-recovery-acts
title: Limit how often a program restarts a service by itself
kind: rule
summary: When a program restarts or resets a service by itself, limit how often it may do so, and keep checking and logging while the limit holds a restart back.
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

When a program watches a service and restarts or resets it by itself, limit how often it may do that:

- Set a maximum number of restarts in a period and a minimum wait between two, for example three in an
  hour, ten minutes apart.
- Save the time of each restart in a file. A program that starts anew for each check, as from cron,
  otherwise forgets the earlier ones.
- When the limit is reached, skip only the restart. Go on checking the service, and log that a restart
  was due and that the limit held it back.

## Why

A restart that does not help is otherwise repeated for as long as the fault lasts, and the service
never gets the time to come up.

## Seen in practice

An early version stopped all monitoring for 15 minutes after a restart. Failures in that time were
noticed late, so the pause was replaced by a limit on the repair alone.

## Notes

Reworded in review (2026-12-23), on the library owner's decision: it did not say what repairs what. The
numbers are an example, not from the source.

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
