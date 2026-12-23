---
id: web/subscribe-to-the-part-of-the-store-you-show
title: Subscribe to the part of the store you show
kind: rule
summary: A component reads the client store through its hook with a selector for the fields it shows, never the whole store and never a one-off read.
scope: stack
applies_to: [react]
tags: [state, performance]
params: {}
requires: []
conflicts: []
related:
  - web/server-state-stays-out-of-the-ui-store
  - web/memoize-only-after-measuring
  - web/rapid-handlers-read-the-latest-state
enforced_by: []
status: draft
---

## Rule

In a component, read the client store through its hook, with a selector that picks the fields the
component shows: `useStore((s) => s.count)`.

- Not the whole store (`useStore()`): the component then renders again on every change to anything
  in it.
- Not a one-off read (`useStore.getState().count`) while rendering: it does not subscribe, so the
  component keeps showing the old value.

Direct reads are for code outside rendering, such as event handlers and listeners. In an update,
return new objects; a store that is changed in place may tell nobody.

## Why

Both mistakes look right in the code and on the first render. One makes the page slow, the other
makes it stale, and neither gives an error.

## Variants

The source uses Zustand. Redux has the same pair in `useSelector` and `store.getState()`.

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/troubleshooting-standards.mdc
  locator: Component not updating after store state change
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/zustand-standards.mdc
  locator: Subscriptions and lifecycle
  origin: unknown
  backed_by: stated
```
