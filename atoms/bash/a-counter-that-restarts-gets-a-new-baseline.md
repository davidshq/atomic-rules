---
number: 1
id: bash/a-counter-that-restarts-gets-a-new-baseline
title: A counter that restarts gets a new baseline
kind: rule
summary: When a counter you compare between runs starts again, because its owner was replaced or restarted, store a new baseline instead of reporting a drop.
scope: stack
applies_to: [bash]
tags: [monitoring]
params: {}
requires: []
conflicts: []
related:
  - code/outside-ids-are-a-cache-not-an-identity
  - code/write-the-new-value-after-its-readers-are-done
enforced_by: []
status: draft
---

## Rule

Next to a counter that you read on each run (bytes, requests, rows), store the identity of what
counts: the process id and start time, the session id, the key id. If the identity has changed, save
the new value as the baseline and draw no conclusion in that run. The first run, which has no
baseline, is treated the same way.

## Why

A counter that went from a million to zero looks like a failure. Usually its owner was only
replaced, which is normal operation.

## Further reading

- [Query functions](https://prometheus.io/docs/prometheus/latest/querying/functions/): `rate` and
  `increase` adjust for a counter that was reset because its target restarted.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/adr/0020-sa-rekey-detection-and-handling.md
  locator: Decision
  origin: unknown
  backed_by: incident
```
