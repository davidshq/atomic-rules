---
number: 19
id: code/a-cache-does-not-decide-who-is-locked-out
title: A cache does not decide who is locked out
kind: rule
summary: A store that spreads changes with a delay may be used to grant access, not to withdraw it; when withdrawing, remove the thing itself too.
scope: universal
applies_to: []
tags: [caching, security]
params: {}
requires: []
conflicts: []
related:
  - code/check-the-real-state-before-a-critical-action
enforced_by: []
status: draft
---

## Rule

Before you use a cache or an eventually consistent store for access checks, ask how long an old
entry can live. A late grant is harmless. A late withdrawal means that something withdrawn is still
served. For withdrawals, check the main database, or also delete the file and clear the caches in
front of it.

## Why

The delay looks the same in both directions in a test, but only one direction leaks something.

## Seen in practice

The source's store can take more than 60 seconds to pass on a change, so a rejected picture could
still be served from it.

## Further reading

- [How KV works](https://developers.cloudflare.com/kv/concepts/how-kv-works/): an example of such a
  store; a change can take 60 seconds or more to be visible everywhere.

## In other rule sets

- [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill/blob/ff8913ca900023b4b50b7d0db54fb9c321d7d29f/skills/security-audit/DATA-ISOLATION-AND-LIFECYCLE.md#L69) (part)

## Sources

```yaml
- repo: davidshq/mac-curate
  commit: fad532efef24
  path: docs/DECOUPLING.md
  locator: KV is eventually consistent
  origin: unknown
  backed_by: stated
```
