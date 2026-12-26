---
number: 94
id: code/validate-at-the-boundary
title: 'Validate at the boundary: check outside data where it enters the program'
kind: rule
summary: Check API responses, parsed JSON, browser storage and user options against a schema or type guard on arrival; never cast them to the expected type.
scope: universal
applies_to: []
tags: [validation, types, security, apis]
params: {}
requires: []
conflicts: []
related:
  - typescript/no-any-in-typescript
  - typescript/parse-numbers-strictly
enforced_by: []
status: draft
---

## Rule

Data from outside the program is unknown until it has been checked. That includes responses from an
API you do not control, `JSON.parse` output, browser storage your own code wrote, environment values
and options passed by a caller.

- Check it once, where it comes in, with a schema or a type guard. On failure, throw or fall back
  with a message that says what was wrong.
- Never cast it to the type you expect.
- Before a value goes into a URL, a sort clause or a file name, check it against the list of allowed
  values.
- Do not let `NaN` or a missing field travel on as if it were a value.

## Why

A cast tells the compiler that something is true without checking it. When the service changes a
field, or storage holds last year's format, the failure appears deep in unrelated code.

## Variants

The sources use Zod's `safeParse` on responses, and type guards on browser storage.

## Further reading

- [Input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html):
  what to check, and where.
- [Zod basics](https://zod.dev/basics): how to check data against a schema, and `safeParse`.

## Sources

```yaml
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: .cursor/rules/project-standards.mdc
  locator: External data; Security
  origin: unknown
  backed_by: stated
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: .cursor/skills/typescript-conventions/SKILL.md
  locator: Validation; Numbers from external data; URL building
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: Validate localStorage Data Before Use
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: Separate Shared State Per Context, Additional Protection
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/typescript-standards.mdc
  locator: Type guards and assertion functions
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Validate Supabase Data at Runtime
  origin: unknown
  backed_by: stated
```
