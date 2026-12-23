---
id: review/keep-a-list-of-accepted-risks
title: Keep a list of accepted risks and leave them out of reviews
kind: rule
summary: Record each known problem that was judged acceptable, with the reason and the date, so that later reviews do not report it again.
scope: universal
applies_to: []
tags: [risks, findings, documentation]
params:
  risks_file: the file that lists the accepted risks
requires: []
conflicts: []
related:
  - review/check-the-whole-codebase-and-its-direction
  - review/verify-a-finding-before-reporting-or-fixing-it
enforced_by: []
status: draft
---

## Rule

Keep the problems that were reviewed and judged acceptable in `{{risks_file}}`. Each entry says:

- where the problem is, and what can go wrong;
- why it is acceptable: how likely it is, how much harm it does, and what a fix would cost;
- the date it was accepted.

Read the list before a review, and do not report what is on it again. When a change removes a risk,
take the entry off the list, and note when and how it was solved.

## Why

A review starts without memory of the last one, so it finds the same harmless race every time, and
somebody has to judge it again. The written reason also shows when the judgment no longer holds.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/ACCEPTABLE_RISKS.md
  locator: whole file
  origin: unknown
  backed_by: stated
```
