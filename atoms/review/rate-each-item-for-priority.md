---
number: 214
id: review/rate-each-item-for-priority
title: Rate each item of a document for priority
kind: procedure
summary: Go through a list of findings or recommendations as a pragmatic engineer and put a priority, with a short reason where useful, on each item's heading.
scope: universal
applies_to: []
tags: [recommendations, triage, backlog]
params: {}
requires: []
conflicts: []
related:
  - review/role-played-review-panel
  - review/findings-first-by-severity
enforced_by: []
status: draft
---

## Steps

Given a document of findings, recommendations or ideas:

1. Read all of it before rating anything.
2. As a pragmatic engineer, give each item a priority from P0 (do it now) to P3 (probably never),
   weighing what it prevents or enables against its cost.
3. Write the priority into the item's heading, or as its first bullet if it has no heading. Do not
   reorder or reword the items.
4. Add a comment only where it says something the item does not: a cheaper alternative, a
   dependency, a reason not to do it.
5. In the reply, name the P0 and P1 items, and any the rating says to drop.

## Why

Reviews by an agent produce long lists in which every item sounds equally worth doing. A separate
pass that only ranks shows the few that matter, and gives the user something to agree or disagree
with, item by item.

## Notes

The sources are one sentence each: a pragmatic engineer reviews each item and puts a rating in its
heading. The meaning of the levels, the reading order and the reply were added here.

## Sources

```yaml
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: .cursor/skills/pragmatic-rating/SKILL.md
  locator: whole skill
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/skills/pragmatic-doc-review/SKILL.md
  locator: whole skill
  origin: unknown
  backed_by: stated
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .cursor/commands/pragverify.md
  locator: Decision framework; Output format
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/codebase-review.md
  locator: '"general priority ... as well as the pragmatic priority"'
  origin: user
  backed_by: stated
- repo: davidshq/chronicle
  commit: 454d9554bbd1
  path: .claude/commands/codebase-review.md
  locator: first bullet
  origin: user
  backed_by: stated
```
