---
number: 29
id: code/check-fuzzy-search-results-for-an-exact-match
title: Check fuzzy search results for an exact match
kind: rule
summary: A search endpoint returns similar things; before acting on a hit as "the" record, compare the exact field yourself, and do nothing if several match.
scope: universal
applies_to: []
tags: [api, search]
params: {}
requires: []
conflicts: []
related:
  - code/outside-ids-are-a-cache-not-an-identity
enforced_by: []
status: draft
---

## Rule

When you look up a record through a service's search, compare the field that identifies it (the
address, the name, the number) with each hit in your own code. Act only on an exact match. If a
looser comparison is all you have, act only when it leaves exactly one candidate.

## Why

A search is built to return something. Taking the first hit works in tests and then links or changes
the wrong record.

## Further reading

- [Search](https://docs.stripe.com/search): an example of a search that also lags; a record made just
  now may be missing from it.

## Sources

```yaml
- repo: davidshq/bookmarks-raindrop-sync
  commit: 620a3829816c
  path: docs/raindrop-api-best-practices.md
  locator: Listing and pagination, Search caveats
  origin: unknown
  backed_by: stated
```
