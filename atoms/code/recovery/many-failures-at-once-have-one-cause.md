---
number: 52
id: code/many-failures-at-once-have-one-cause
title: Many failures at once have one cause
kind: rule
summary: 'When a program monitors several things and most fail in the same check, treat it as one shared fault: one report and one repair attempt, not one for each.'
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

When a program monitors several things, such as servers, connections or sites, look at all the results of
a check before acting on any:

- If all of them fail, or more than a share you have set, treat it as one fault that they have in common,
  such as the network.
- Send one report, and make one repair attempt.
- Hold back the repairs of the single items until the shared fault is over.

## Why

Independent things rarely fail in the same minute. When they do, the cause is something they share.
Repairs that all start at once get in each other's way and use up the limit on repairs.

## Notes

Reworded in review (2026-12-23), to say plainly which programs it is for.

## Further reading

- [Alertmanager](https://prometheus.io/docs/alerting/latest/alertmanager/): groups the alerts of a large
  outage into one, and holds back those that another alert explains.

## In other rule sets

- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/afg/references/motions.md#L11) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/adr/0031-system-wide-failure-detection-and-coordination.md
  locator: Decision
  origin: unknown
  backed_by: incident
```
