---
number: 20
id: code/a-check-that-could-not-run-is-not-a-failure
title: A check that could not run is not a failure
kind: rule
summary: Keep "down" apart from "could not tell"; when the check's own tool or network is missing, log it and take no action that interrupts anything.
scope: universal
applies_to: []
tags: [recovery, monitoring]
params: {}
requires: []
conflicts: []
related:
  - code/automatic-recovery-goes-from-narrow-to-wide
  - bash/scheduled-scripts-do-not-rely-on-path
  - code/a-missing-record-is-not-a-delete
enforced_by: []
status: draft
---

## Rule

A health check has three results: up, down and unknown. Report unknown when the command it needs is
missing, fails or hangs, or when its output cannot be read.

- Before calling a remote service down, check your own side: a route, name resolution, the local
  interface.
- On unknown, log it and warn. Do not restart, delete or fail over anything.

## Why

A check that is broken looks the same as a service that is down. If the two are not kept apart, a
missing tool restarts healthy services, and a local outage starts repairs that cannot succeed.

## Seen in practice

A scheduled monitor ran with a short `PATH` and found neither of its two tools. It took that for a
dead connection and began to repair one that worked.

## Further reading

- [Implementing health checks](https://aws.amazon.com/builders-library/implementing-health-checks/):
  weighs thorough checks against the harm that one false alarm does when machines act on it.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/adr/0026-detection-reliability-safeguard.md
  locator: Decision
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/adr/0025-network-partition-detection.md
  locator: Decision
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/ISSUES_AND_TECH_DECISIONS.md
  locator: False positives — environment
  origin: unknown
  backed_by: incident
```
