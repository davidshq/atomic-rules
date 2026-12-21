---
id: testing/machine-time-is-the-users-time
title: A run's machine time is the user's time
kind: rule
summary: Never call a run cheap because only a machine runs it; size each run to what the change can touch, and announce the duration of long ones.
scope: universal
applies_to: []
tags: [test-runs, cost]
params: {}
requires: []
conflicts: []
related: [workflow/count-effort-in-agent-time]
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: docs/rules/panel.md
    locator: rule 4, "A run's machine time is the user's time"
    origin: user
    backed_by: stated
    date: 2026-11-18
---

## Rule

The user waits for a run's result, and the machine can do nothing else meanwhile. So never call a run
cheap because only a machine runs it. Size each run to what the change can touch: the smallest set
that would show what could break, never the size of the last run by habit. Before a run of more than a
few minutes, say how long it will take and why that size.

## Why

An agent does not feel a 40-minute run. The user does: it is 40 minutes before they can review, and a
shared test machine is taken for that long.
