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

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/typescript-patterns/SKILL.md#L57): "Prefer `unknown` and narrow it. When you truly need a fallback, prefer
  an explicit loosening with a comment over a silent `any`."
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/arkts.md#L45), in the TypeScript part of an ArkTS review guide: "Using `any` type is
  prohibited; if unavoidable, a comment explaining the reason is required"
- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/mcp-builder/reference/node_mcp_server.md#L491), in a guide to MCP servers in TypeScript:
  "Use proper types or `unknown` instead of `any`"
- [earendil-works/pi](https://github.com/earendil-works/pi/blob/2792f475002666ecf0cc16ac97d1f8db976778cb/AGENTS.md#L19): "No `any` unless absolutely necessary."
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-code-review/references/personas/maintainability-reviewer.md#L42), in review checks for typed languages:
  "Type safety holes - new `any`, `@ts-ignore`, unchecked `as` casts"
- [mcollina/skills](https://github.com/mcollina/skills/blob/80b0da77af6efaed18e8741d9905cac5b95ead08/skills/typescript-magician/SKILL.md#L22): "Eliminate all `any` types with proper typing"
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/docs/generated/rules-catalog.md#L106): "Avoid the any type - use unknown, generics, or type guards
  instead"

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
