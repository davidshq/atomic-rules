---
id: code/many-failures-at-once-have-one-cause
title: Many failures at once have one cause
kind: rule
summary: 'When all or most targets fail in the same check, treat it as one shared fault: one report and one repair attempt, not one for each target.'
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

A program that watches several targets compares their results before it acts. If all of them, or
more than a set share, fail together, it records one shared failure, and one target tries the
repair. The others wait until the shared failure is over.

## Why

Independent things rarely fail in the same minute. When they do, the cause is something they share.
Repairs that all start at once get in each other's way and use up the limit on repairs.

## Further reading

- [Alertmanager](https://prometheus.io/docs/alerting/latest/alertmanager/): groups the alerts of a large
  outage into one, and holds back those that another alert explains.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/adr/0031-system-wide-failure-detection-and-coordination.md
  locator: Decision
  origin: unknown
  backed_by: incident
```
