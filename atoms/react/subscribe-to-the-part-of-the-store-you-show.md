---
number: 205
id: react/subscribe-to-the-part-of-the-store-you-show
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
  - react/server-state-stays-out-of-the-ui-store
  - react/memoize-only-after-measuring
  - react/rapid-handlers-read-the-latest-state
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
- Not a selector that builds a new object or array (`(s) => ({ a: s.a, b: s.b })`): the result looks
  changed every time, so the component renders too often, and in Zustand 5 it can loop until it crashes.
  Use one selector per field, or wrap it in `useShallow`.

Direct reads are for code outside rendering, such as event handlers and listeners. In an update,
return new objects; a store that is changed in place may tell nobody.

## Why

The first two mistakes look right in the code and on the first render. One makes the page slow, the other
makes it stale, and neither gives an error.

## Variants

The source uses Zustand. Redux has the same pair in `useSelector` and `store.getState()`.

## Notes

Added in review (2026-12-23), not in the source: the selector that builds a new object.

## Further reading

- [Zustand: useShallow](https://zustand.docs.pmnd.rs/learn/guides/prevent-rerenders-with-use-shallow): a
  selector causes a render when its result is not the same object as before.
- [Redux: Deriving Data with Selectors](https://redux.js.org/usage/deriving-data-selectors): the same for a
  selector that returns a new array or object.
- [Zustand: migrating to v5](https://zustand.docs.pmnd.rs/reference/migrations/migrating-to-v5): why such a
  selector can now loop without end.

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
