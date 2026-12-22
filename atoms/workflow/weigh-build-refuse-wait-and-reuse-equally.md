---
id: workflow/weigh-build-refuse-wait-and-reuse-equally
title: Weigh build, refuse, wait and reuse as equal options
kind: rule
summary: When asked whether to add a capability, treat building, refusing, waiting and composing existing features as equal options; pick one and say why.
scope: universal
applies_to: []
tags: [product, recommendations, decisions]
params: {}
requires: []
conflicts: []
related:
  - docs/keep-a-not-doing-list
  - docs/keep-a-monitor-for-worth-list
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/methodology-agnostic-product.mdc
    locator: second paragraph
    origin: user
    backed_by: incident
    date: 2026-10-03
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/agent-rules-ledger.md
    locator: methodology-agnostic-product entry, 2026-10-03
    origin: user
    backed_by: incident
    date: 2026-10-03
---

## Rule

When recommending whether to add a capability, weigh four answers as equal contenders:

- **ship** a product slice;
- **refuse** it (and record that);
- **wait**, with criteria for revisiting;
- **recipe**: show how existing features already compose to do the job.

Do not default to any one of them, and do not rank the recipe below a product slice. Pick whichever fits
the job, and say why.

## Why

An agent asked whether to build something answers with a build plan by default, and once corrected tends
to swing to the opposite default. Naming all four as equals avoids both.

## Seen in practice

The user corrected the rule twice. First, a review closed on "compose what exists" after the user had
asked whether to build. Then the corrected rule called the recipe "an option, not the close", which
ranked it below building. Naming all four as equals is the version that held.
