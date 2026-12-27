---
number: 416
id: web/cancel-the-request-that-was-overtaken
title: Cancel the request that was overtaken
kind: rule
summary: When a new search or filter starts, or the view closes, abort the earlier request, and never show an answer that belongs to older input.
scope: stack
applies_to: [web]
tags: [async, races]
params: {}
requires: []
conflicts: []
related:
  - code/avoid-race-conditions
  - web/query-keys-hold-every-input
enforced_by: []
status: draft
---

## Rule

For work that starts again as the user types or selects, keep an `AbortController`. Abort the
earlier request before you start the next one, and abort it when the view closes. Before you show a
result, check that it was not aborted. An abort is not an error, so do not report it as one.

## Why

Answers do not arrive in the order the requests were sent. Without this, the slow answer for "ca"
replaces the right one for "cat".

## Further reading

- [React: useEffect](https://react.dev/reference/react/useEffect): answers may arrive in a different order than
  the requests were sent.
- [MDN: AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController): how to abort a
  request.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/angular-developer/references/resource.md#L47)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/memory-leaks/SKILL.md#L23)
- [mcollina/skills](https://github.com/mcollina/skills/blob/80b0da77af6efaed18e8741d9905cac5b95ead08/skills/node/rules/async-patterns.md#L120) (part)

## Sources

```yaml
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/DEVELOPMENT.md
  locator: AbortController for Async Cancellation
  origin: unknown
  backed_by: stated
```
