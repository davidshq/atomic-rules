---
number: 409
id: typescript/parse-numbers-strictly
title: Parse numbers from users strictly
kind: rule
summary: Reject input that is not entirely a number; `parseInt` turns "250abc" into 250, so a typo is saved as a value nobody entered.
scope: stack
applies_to: [javascript, typescript]
tags: [validation, silent-failures]
params: {}
requires: []
conflicts: []
related:
  - code/validate-at-the-boundary
enforced_by: []
status: draft
---

## Rule

Parse numeric input from forms, query strings, command-line options and settings with one strict
helper that rejects anything that is not entirely a number. Trim the text, match it against
`/^-?\d+(\.\d+)?$/`, or `/^-?\d+$/` where a whole number is needed, and only then convert it with
`Number()` and check the result with `Number.isFinite`, or `Number.isSafeInteger` for a whole number:
`9007199254740993` otherwise becomes `9007199254740992` without an error. Keep an id as text, even if
it has only digits.

`Number()` alone is not enough: it reads empty or blank text as 0, and accepts `0x10` and `1e3`. Do not
use `parseInt` or `parseFloat` for this.

On invalid input, answer with an error that names the field. Do not fall back to a default silently.

## Why

`parseInt` reads digits until it meets something else and discards the rest. A malformed value is
then stored and used as if the user had entered it.

## Seen in practice

A codebase review found forms and API parameters that could save a value the user never meant,
because the input was read with `parseInt`.

## Notes

Corrected in review (2026-12-23): the rule relied on `Number()` and rejected only the empty string, so
that a value of spaces was saved as 0. The patterns are not in the source.

Added in review (2026-12-23), not in the source: the check for whole numbers that are too large.

## Further reading

- [parseInt](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/parseInt):
  ignores the first character that does not fit, and everything after it.
- [Number.isSafeInteger](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/isSafeInteger):
  which whole numbers a JavaScript number can hold exactly.

## In other rule sets

- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/workflows/settings-advanced.md#L95) (part)

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Settings - Strict numeric validation for user input
  origin: unknown
  backed_by: incident
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: .cursor/skills/typescript-conventions/SKILL.md
  locator: Numbers from external data
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CODE_STANDARDS.md
  locator: User-Supplied Numeric Input
  origin: unknown
  backed_by: stated
```
