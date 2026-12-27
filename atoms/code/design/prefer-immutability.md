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

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/rust/coding-style.md#L21)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/immutable-patterns/references/rule.md#L7)
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/kotlin.md#L133) (part)
- [palkan/layered-rails-skills](https://github.com/palkan/layered-rails-skills/blob/8fb4b26b674dc01612d582f0328bc6cf9bb0ce85/layered-rails/skills/layered-rails/references/patterns/value-objects.md#L33) (part)
- [steipete/agent-scripts](https://github.com/steipete/agent-scripts/blob/f96095604b87c0541e02d8652237a6d79481a9a6/skills/swift-concurrency-expert/SKILL.md#L31) (part)

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Avoid mutability and state
  origin: unknown
  backed_by: stated
```
