---
number: 401
id: typescript/check-what-an-index-returns
title: Check what an index returns
kind: rule
summary: Turn on noUncheckedIndexedAccess, treat every array or map lookup as possibly missing, and do not weaken the shared config to silence an error.
scope: stack
applies_to: [typescript]
tags: [types, compiler-options]
params: {}
requires: []
conflicts: []
related:
  - typescript/eslint-and-prettier
  - typescript/no-any-in-typescript
  - tooling/lint-ratchet-with-a-per-file-baseline
  - testing/never-weaken-a-check-to-make-it-pass
enforced_by: []
status: draft
---

## Rule

Set `"strict": true` and also `"noUncheckedIndexedAccess": true`, which `strict` does not include.
The type of `list[i]` and `map[key]` then includes `undefined`, and the code has to check before it
uses the value.

When a compiler option reports an error, fix the code. Do not relax the project's shared compiler
settings to make one file pass.

## Why

Without the option, TypeScript says that `list[0]` is always there, even for an empty list. It is
one of the few places where strict code still fails at run time with "undefined is not an object".

## Notes

In an existing codebase the option can report hundreds of places at once. Introduce it as a change
of its own.

## Further reading

- [TSConfig, noUncheckedIndexedAccess](https://www.typescriptlang.org/tsconfig/noUncheckedIndexedAccess.html): what the option
  adds to the type.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/typescript-patterns/SKILL.md#L45): "`noUncheckedIndexedAccess` makes array and record access
  possibly-undefined ... If it produces too much noise, this is the pattern to add, not the flag to remove"
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/no-unchecked-indexed-access/references/rule.md#L3): "Enable noUncheckedIndexedAccess in tsconfig.json to
  make array and object index access return T | undefined, forcing explicit null checks"

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/typescript-standards.mdc
  locator: Type safety principles
  origin: unknown
  backed_by: stated
```
