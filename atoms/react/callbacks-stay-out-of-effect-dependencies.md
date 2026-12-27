---
number: 200
id: react/callbacks-stay-out-of-effect-dependencies
title: Callbacks stay out of effect dependencies
kind: rule
summary: A hook that takes a callback or an options object keeps the latest one in a ref; as an effect dependency it would rerun the effect on every render.
scope: stack
applies_to: [react]
tags: [hooks]
params: {}
requires: []
conflicts: []
related:
  - supabase/each-subscription-has-a-name-and-a-watched-status
  - code/release-what-you-register
enforced_by: []
status: draft
---

## Rule

Callers pass inline functions and object literals, which are new on every render. In a component or
hook that uses one inside `useEffect`:

- store it in a ref, update the ref in an effect of its own, and call it through the ref;
- list only the values that should restart the effect, such as an id or an open flag.

In React 19.2 or later, `useEffectEvent` does this without the ref.

## Why

Otherwise each render of the parent tears the effect down and sets it up again. A subscription
reconnects without end, and a dialog takes the focus back while the user types.

## Notes

`useEffectEvent` was added in extraction.

## Further reading

- [React: Separating Events from Effects](https://react.dev/learn/separating-events-from-effects): why some
  code in an effect must not restart it.
- [React: useEffectEvent](https://react.dev/reference/react/useEffectEvent): call it only from effects, and do
  not use it just to silence a missing dependency.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/react-performance/SKILL.md#L393) (part)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/REACT_BEST_PRACTICES.md
  locator: Avoid Object Literals in useEffect Dependencies; Avoid Callback Functions in useEffect Dependencies
  origin: unknown
  backed_by: incident
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/dev/REALTIME_PATTERNS.md
  locator: Key Design Decisions
  origin: unknown
  backed_by: stated
```
