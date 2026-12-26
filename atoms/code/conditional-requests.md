---
number: 23
id: code/conditional-requests
title: 'Conditional requests: ask whether it changed before downloading'
kind: rule
summary: Store the ETag of a resource you fetch repeatedly and send it with `If-None-Match`; on a 304 answer, keep your copy and renew its time.
scope: universal
applies_to: []
tags: [caching, http, etag]
params: {}
requires: []
conflicts: []
related:
  - code/serve-the-last-good-copy-and-say-so
  - code/one-rate-budget-for-all-callers
enforced_by: []
status: draft
---

## Rule

For a resource that you fetch again and again, store the `ETag` header of the answer beside the
data. Send it as `If-None-Match` with the next request. A 304 answer means that nothing changed:
keep the stored data and set its fetch time to now.

## Why

Most refreshes find nothing new. A 304 has no body, so the refresh costs almost nothing.

## Further reading

- [If-None-Match](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-None-Match):
  the header, and what a server answers when nothing changed.
- [Best practices for using the REST API](https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api):
  at GitHub, a 304 to an authenticated request does not count against the rate limit.

## Sources

```yaml
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/adr/0002-caching-strategy.md
  locator: ETag Implementation
  origin: unknown
  backed_by: stated
```
