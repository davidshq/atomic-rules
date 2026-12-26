---
number: 34
id: code/deduplicate-on-every-identifying-attribute
title: Deduplicate on everything that identifies the item
kind: rule
summary: Build the key for removing duplicates from every attribute that tells two items apart, and test it with two items that differ in only one.
scope: universal
applies_to: []
tags: [data, keys]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

Before you remove duplicates, list the attributes that together identify an item, and use all of
them as the key. Test with two items that agree in all but one of these. If the key is a shortened
hash, handle two different items that get the same one.

## Why

With an attribute missing, two different items count as one and the second disappears. Nothing
fails, and the result is only too short.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: Summary, item 30; lesson 26, Handle Hash Collisions in Anonymization Functions
  origin: unknown
  backed_by: incident
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/ISSUES_AND_TECH_DECISIONS.md
  locator: Recovery failures
  origin: unknown
  backed_by: stated
```
