---
number: 508
id: code/composition-over-inheritance
title: 'Composition over inheritance: reuse code by holding an object, not by extending its class'
kind: rule
summary: To reuse code, give a class the object it needs or call a function; extend a class only for a true subtype, or where the framework requires it.
scope: universal
applies_to: []
tags: [design, inheritance, coupling]
params: {}
requires: []
conflicts: []
related:
  - code/dry
  - code/single-responsibility
  - code/yagni
enforced_by: []
status: draft
---

## Rule

- When a class needs behavior that another class has, hold an instance of it and call it, or move the
  behavior into a function that both call. Do not extend a class only to get at its methods.
- Extend a class when the new one is a true subtype, so that every caller of the parent can be given the
  child and still work, or when the framework expects it, as with a base controller or an exception class.
- If a child would have to disable an inherited method, or override it to do something unrelated, it is not
  a subtype. Use composition.
- Do not add a base class to share code between two classes that have nothing else in common.
- Leave a class hierarchy that works as it is, unless the user asks for a change.

## Why

A child class depends on how its parent works inside, not only on what it promises, so a change to the
parent can break children that nobody was looking at. It also gets everything the parent has, wanted or
not. An object that is held is used only through its public methods, and can be replaced by another.

## Notes

Composition has a cost: methods may have to be passed on by hand. Where a child differs from its parent in
one or two methods and is a true subtype, inheritance is shorter and is allowed here.

Written at the library owner's request, not extracted from a repo. The wording and the exceptions are the
agent's.

## Further reading

- [Composition over inheritance](https://en.wikipedia.org/wiki/Composition_over_inheritance): the benefits,
  the cost of passing methods on, and why it is a suggestion and not a law.
- [React: composition vs inheritance](https://legacy.reactjs.org/docs/composition-vs-inheritance.html): advises
  composition for reuse between components, and a plain module for shared logic that is not interface.

## In other rule sets

- [emilkowalski/skills](https://github.com/emilkowalski/skills/blob/82d613b20ae1ef6e8c1951232d8f8edabf784f95/skills/write-swift/SKILL.md#L199)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/react/patterns.md#L145) (part)

## Sources

```yaml
- repo: local
  commit: none
  path: session
  locator: request for an atom on composition over inheritance
  origin: user
  backed_by: stated
  date: 2026-12-25
```
