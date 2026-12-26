---
number: 70
id: code/prefer-immutability
title: 'Prefer immutability: make a new value instead of changing an existing one'
kind: rule
summary: Prefer making a new value to mutating one, above all one that other code can see; where changing in place is the better choice, keep it local or say so.
scope: universal
applies_to: []
tags: [functions, state]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

Prefer making a new value to changing one that exists. This is a preference, not a ban.

- It matters most for what other code can see: an object or a list you were given, a module-level
  variable, a cached value. Return a copy with the change instead.
- A shallow copy still shares the objects inside it, so copy each level that you change.
- Declare a variable so that it cannot be reassigned, unless it has to be.
- Changing in place is fine for what the function has just made itself, such as a list it is filling.
  Copying the whole list for each item is slow.
- Where changing a shared value in place is the better choice, for example for speed, let the name and
  the documentation say that it does.

## Why

Others may hold the same object. A change made in one function shows up in places that never called it,
and a value that can change anywhere has to be traced everywhere.

## Notes

Changed in review (2026-12-23), on the library owner's decision: the atom covered only parameters. The
source is wider and stricter: do not reassign variables, change properties or push to arrays. In a test
in Node, a list of 50,000 items took 8 seconds to build by copying, and under 1 ms with `push`.

## Further reading

- [Keeping components pure](https://react.dev/learn/keeping-components-pure): changing what existed
  before the call is the problem; changing what the function just made is fine.
- [Immutable update patterns](https://redux.js.org/usage/structuring-reducers/immutable-update-patterns):
  how to copy each level of a nested object, and common mistakes.

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Avoid mutability and state
  origin: unknown
  backed_by: stated
```
