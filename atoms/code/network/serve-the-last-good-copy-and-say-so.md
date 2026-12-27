---
number: 85
id: code/serve-the-last-good-copy-and-say-so
title: Serve the last good copy, and say so
kind: rule
summary: When a refresh fails and an older copy is stored, show the older copy with a note that it is old; fail only when there is nothing to show.
scope: universal
applies_to: []
tags: [caching, http, stale-if-error, graceful-degradation]
params: {}
requires: []
conflicts: []
related:
  - code/no-success-message-after-a-failure
enforced_by: []
status: draft
---

## Rule

When fetching data for display fails, return the stored copy even if it has expired, and tell the
user that it is old and when it was fetched. Raise the error only when no copy exists.

Do not do this for data that decides about access, money or a deletion. There, an old answer is a
wrong one.

## Why

Old data with a label is more useful than an error page. Old data without a label is a silent
failure.

## Notes

The time of the fetch and the exception for critical data were added in extraction.

## Further reading

- [RFC 5861](https://www.rfc-editor.org/rfc/rfc5861): `stale-if-error`, the same idea as an HTTP header
  for caches.

## In other rule sets

- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/claude-for-manufacturing/skills/quote-build/reference/date-and-load.md#L89) (part)

## Sources

```yaml
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/adr/0007-error-handling-and-rate-limiting.md
  locator: Graceful Degradation
  origin: unknown
  backed_by: stated
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/adr/0002-caching-strategy.md
  locator: Decision
  origin: unknown
  backed_by: stated
```
