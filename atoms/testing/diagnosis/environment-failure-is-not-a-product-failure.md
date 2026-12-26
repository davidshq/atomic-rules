---
number: 282
id: testing/environment-failure-is-not-a-product-failure
title: A known environment fault is reported as "not tested"
kind: rule
summary: When a check fails for a known fault of the environment, report it as not tested, never as a fault of the program, and do not troubleshoot the environment.
scope: universal
applies_to: []
tags: [environment, reporting]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

Keep a list of this setup's known environment faults, each with what was tried, when, and the route
that works instead. When a check fails in one of those ways:

- report it as **not tested**, never as a fault of the program;
- take the known route, or stop and say so, and try once more later;
- do not troubleshoot the environment or change its settings.

Write known environment faults down where you will see them.

## Why

An agent meeting a failed download or a refused connection will spend an hour on the network, and may
change settings the user depends on, for a fault that was diagnosed weeks ago. And a result of "failed"
for a check that never ran hides that the program is untested there.

## Seen in practice

Downloads inside one kind of local VM always arrived corrupted: 17 tries over a month, with network
offloads turned off as well. The fix that held was to download on the host and copy the file in.

A browser-automation server that died at launch for a missing sandbox flag was diagnosed from scratch on
every walk, until one line in the session hazards said it is never a product or suite fault.

## In other rule sets

- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/pregate.md#L2431)
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/.github/workflows/bug-test.md#L197)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/testing.md
  locator: '"Downloads inside a Hyper-V VM or WSL on this machine can arrive corrupted"'
  origin: user
  backed_by: incident
  date: 2026-12-01
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/project-overview.mdc
  locator: Playwright MCP bullet
  origin: unknown
  backed_by: incident
  date: 2026-09-16
```
