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
  - typescript/no-non-null-assertions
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

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/typescript-standards.mdc
  locator: Type safety principles
  origin: unknown
  backed_by: stated
```
