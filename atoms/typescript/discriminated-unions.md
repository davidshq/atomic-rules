---
number: 403
id: typescript/discriminated-unions
title: 'Discriminated unions: one tag field tells the variants apart'
kind: rule
summary: Model a value that takes several forms as a union with one shared literal field, and switch on it, instead of one type full of optional fields.
scope: stack
applies_to: [typescript]
tags: [types, unions]
params: {}
requires: []
conflicts: []
related:
  - typescript/no-any-in-typescript
  - code/validate-at-the-boundary
  - typescript/eslint-and-prettier
enforced_by: []
status: draft
---

## Rule

When a value has several forms (loading, loaded, failed; an HTTP error or a network error), write a
type for each form, give them all the same literal field, such as `status` or `kind`, and join them
in a union. Each form holds only the fields it really has.

```ts
type Remote<T> =
  | { status: "loading" }
  | { status: "ok"; data: T }
  | { status: "error"; error: Error };
```

Read it with a `switch` on that field. In the default branch, assign the value to a variable of type
`never`, so that a new form is a compile error wherever it is not handled.

## Why

One type with `data?`, `error?` and `isLoading` allows combinations that cannot happen, and each
reader has to guess which fields go together. With a tag, the compiler knows what is there.

## Notes

Added here, not in the source: the `never` check.

## Further reading

- [TypeScript Handbook, narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html): discriminated unions, and how
  the compiler narrows them.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/typescript-patterns/references/type-design.md#L21): "When a value can be in multiple shapes, model it as a
  discriminated union with a literal `type`/`kind` field."
- [earendil-works/pi](https://github.com/earendil-works/pi/blob/2792f475002666ecf0cc16ac97d1f8db976778cb/AGENTS.md#L20): "make it a tagged union (a `kind` field) and switch on the tag"
- [mcollina/skills](https://github.com/mcollina/skills/blob/80b0da77af6efaed18e8741d9905cac5b95ead08/skills/typescript-magician/rules/type-narrowing.md#L90) (part): "Use a common property to discriminate between types"

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/typescript-standards.mdc
  locator: Discriminated unions for error shapes; Discriminated unions (state and data)
  origin: unknown
  backed_by: stated
```
