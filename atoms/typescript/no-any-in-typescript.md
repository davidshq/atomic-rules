---
number: 406
id: typescript/no-any-in-typescript
title: No `any` in new TypeScript
kind: rule
summary: Do not write `any`, or disable the lint rule against it; use `unknown` with a type guard, a generic or a real interface.
scope: stack
applies_to: [typescript]
tags: [types, lint]
params: {}
requires: []
conflicts: []
related:
  - code/validate-at-the-boundary
  - code/every-exception-carries-its-reason
enforced_by: []
status: draft
---

## Rule

- Do not use `any` in new code, and do not add a lint suppression to allow it. Fix the type.
- For a value whose type is truly unknown (a caught error, parsed JSON), use `unknown` and narrow it
  with a type guard.
- For structured data, use a generic or an interface.
- Do not get around the compiler with `as unknown as T` in production code either: check the value,
  then narrow it.
- If an untyped library leaves no other way, wrap the call in one small typed function, and say
  there why.

## Why

`any` switches off checking for everything the value touches, so an error surfaces far from its
cause, at run time. An agent reaches for it, or for the suppression, because it is the quickest way
past a type error.

## Further reading

- [Google TypeScript Style Guide](https://google.github.io/styleguide/tsguide.html): `any` can hide severe programming errors; the guide has a
  section on using `unknown` instead.

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/typescript-standards.mdc
  locator: Avoid any
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/ai-standards.mdc
  locator: Type Safety and any
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: Avoid any; Replace as unknown as Type with Runtime Validation
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Type Safety - Replace double-cast with validated coercion
  origin: unknown
  backed_by: stated
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Avoid `any` whenever possible
  origin: unknown
  backed_by: stated
```
