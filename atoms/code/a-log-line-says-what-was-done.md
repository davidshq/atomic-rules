---
id: code/a-log-line-says-what-was-done
title: A log line says what was really done
kind: rule
summary: Describe in the log what this path did and to what, not what the function is called or was meant to do; a fallback gets its own message.
scope: universal
applies_to: []
tags: [logging]
params: {}
requires: []
conflicts: []
related:
  - code/no-success-message-after-a-failure
enforced_by: []
status: draft
---

## Rule

When a function can do its work in more than one way, each way logs its own message. The message
names the operation that ran and how much it affected. If a fallback was used, say so.

## Why

During an incident the log is all there is. If it calls a restart of everything a repair of one
item, the person who reads it looks for the cause in the wrong place.

## Seen in practice

A log said "surgical cleanup completed" for one connection when the fallback had reloaded all of
them.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: lesson 29, Log Messages Must Accurately Reflect the Operation Performed
  origin: unknown
  backed_by: incident
```
