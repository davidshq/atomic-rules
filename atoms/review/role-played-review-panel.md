---
number: 217
id: review/role-played-review-panel
title: A named panel of reviewers, role-played inline
kind: rule
summary: Define "the panel" as a fixed set of reviewer roles the agent plays itself, and give its view and recommendation with every decision put to the user.
scope: personal
applies_to: []
tags: [decisions]
params:
  roles: the fixed roles of the panel
requires: []
conflicts: []
related:
  - review/findings-first-by-severity
  - review/ask-for-premises-before-judging
enforced_by: []
status: draft
---

## Rule

"The panel" means a review by these roles: {{roles}}, and any other role that fits the topic (name the
extra roles and say why). Play the panel yourself, inline; it is not a set of subagents. When a
decision is put to the user, the panel's view comes with it, unasked, with its recommendation.

## Why

A fixed set of viewpoints makes each review cover the same ground, and one word calls for it. Putting
the panel's view beside every question gives the user a recommendation to accept or reject instead of
a bare choice.

## Variants

The source's roles: a pragmatic engineer, an engineer of the system being replaced, a compiler and
languages engineer, an engineer of the implementation language, and a test engineer.

A second source asks every code review to take three perspectives, inline and without subagents: an
expert in the project's framework, a pragmatic engineer, and QA and regression risk.

A third source has a panel for interface work only, loaded when dashboard files are touched: product
designer, power user, frontend engineer, visual designer, product manager, pragmatic engineer, and
accessibility and usability.

Another source has the panel write one document with only its conclusions, not the voices. Its roles
are a network engineer, a software architect, a tester, a platform expert and a senior engineer.

## In other rule sets

- [garrytan/gstack](../../research/145557--garrytan--gstack--2026-12-23.md)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/panel.md
  locator: rule 4, first bullet
  origin: user
  backed_by: stated
  date: 2026-10-26
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Code reviews, "Review from these perspectives"
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/rules/design-review.mdc
  locator: Panel Members; When to Use
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/codebase-review.md
  locator: second bullet
  origin: user
  backed_by: stated
```
