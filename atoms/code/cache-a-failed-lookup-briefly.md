---
id: code/cache-a-failed-lookup-briefly
title: Cache a failed lookup briefly
kind: rule
summary: Remember for a few minutes that a lookup failed, so that every redraw or loop does not repeat a request that has just failed.
scope: universal
applies_to: []
tags: [caching, http]
params: {}
requires: []
conflicts: []
related:
  - code/serve-the-last-good-copy-and-say-so
  - code/retries-are-bounded-and-only-for-transient-errors
enforced_by: []
status: draft
---

## Rule

When a lookup that many places ask for fails, store the failure with a short lifetime, much shorter
than that of a good answer. Until it expires, return the stored failure without a new request. A
refresh that the user asks for skips it.

## Why

A cache that holds only good answers does nothing for a missing record: each view that needs it
sends the request again, and the failures use up the rate limit.

## Variants

The source keeps a failure for five minutes.

## Notes

The exception for a refresh by the user was added in extraction.

## Further reading

- [RFC 2308](https://www.rfc-editor.org/rfc/rfc2308): name servers do the same; it covers answers that
  a name does not exist and, for a shorter time, failures of the server.

## Sources

```yaml
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/adr/0007-error-handling-and-rate-limiting.md
  locator: Error Caching
  origin: unknown
  backed_by: stated
```
