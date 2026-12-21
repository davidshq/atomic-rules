---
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
sources:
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
---

## Rule

Keep a list of this setup's known environment faults, each with what was tried, when, and the route
that works instead. When a check fails in one of those ways:

- report it as **not tested**, never as a fault of the program;
- take the known route, or stop and say so, and try once more later;
- do not troubleshoot the environment or change its settings.

Write known environment faults down where the agent will see them. In a second source, the
browser-automation server dying at launch for a missing sandbox flag was diagnosed from scratch on every
walk, until one line in the session hazards said it is never a product or suite fault.

## Why

An agent meeting a failed download or a refused connection will spend an hour on the network, and may
change settings the user depends on, for a fault that was diagnosed weeks ago. And a result of "failed"
for a check that never ran hides that the program is untested there.

## Seen in practice

Downloads inside one kind of local VM always arrived corrupted: 17 tries over a month, with network
offloads turned off as well. The fix that held was to download on the host and copy the file in.
