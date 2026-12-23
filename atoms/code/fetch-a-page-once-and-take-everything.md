---
id: code/fetch-a-page-once-and-take-everything
title: Fetch a page once and take everything
kind: rule
summary: When several functions read the same page or response, offer one that fetches it once and returns all parts, and use that when you need more than one.
scope: universal
applies_to: []
tags: [http, performance]
params: {}
requires: []
conflicts: []
related:
  - code/read-shared-state-once-per-run
  - code/one-rate-budget-for-all-callers
enforced_by: []
status: draft
---

## Rule

Before adding a function that fetches a page or a record, look whether another one already fetches
the same address. If so, separate the fetching from the parsing, and add a function that fetches
once and returns every part. The single-purpose functions stay for callers who need one part.

## Why

Each extra fetch costs time and part of the rate limit, for data that was already in memory.

## Sources

```yaml
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: docs/DEV-DECISIONS.md
  locator: 'App page consolidation: single fetch for privacy, similar, version history'
  origin: unknown
  backed_by: stated
```
