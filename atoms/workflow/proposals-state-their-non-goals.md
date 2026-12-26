---
number: 485
id: workflow/proposals-state-their-non-goals
title: A proposal states its non-goals
kind: rule
summary: Every proposal has a section on what the change does not do, and a later review finding about something listed there is dropped.
scope: universal
applies_to: []
tags: [specs, planning, scope]
params: {}
requires: []
conflicts: []
related:
  - meta/planning-tool-config-carries-artifact-rules
  - workflow/no-unrequested-hardening
enforced_by: []
status: draft
---

## Rule

Every proposal for a change has a "Non-goals" section: what the change will not do, including what a
reader might expect of it. When the change is reviewed, drop a finding about something the section
lists.

## Why

A reviewer without the scope reports everything the change could have done. Stated non-goals settle
those points once, before the work, instead of again in each review.

## Further reading

- [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/): non-goals are
  things that could reasonably be goals but are left out on purpose.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: openspec/config.yaml
  locator: rules.proposal, first item
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Building, first bullet
  origin: unknown
  backed_by: stated
  date: 2026-09-27
```
