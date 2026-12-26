---
number: 517
id: code/parse-numbers-strictly
title: Parse numbers from users strictly
kind: rule
summary: Reject input that is not entirely a number, and name the field in the error; never keep just the leading digits or fall back to a default silently.
scope: universal
applies_to: []
tags: [validation, silent-failures, input]
params: {}
requires: []
conflicts: []
related:
  - code/parse-true-and-false-explicitly
  - code/validate-at-the-boundary
  - typescript/no-parseint-on-input
  - bash/validate-a-number-before-arithmetic
enforced_by: []
status: draft
---

## Rule

Parse numeric input from forms, query strings, command-line options and settings with one strict
helper that rejects anything that is not entirely a number. Empty and blank text is not a number, and
does not become 0. Before using the language's own conversion for this, check what it does with
`250abc` and with empty text: some keep the leading digits, as Ruby's `to_i` does.

On invalid input, answer with an error that names the field. Do not fall back to a default silently.
Keep an id as text, even if it has only digits.

## Why

A lenient conversion turns a typo into a different, valid number. That number is then stored and used as
if the user had entered it, and nothing shows that it was not.

## Notes

`typescript/no-parseint-on-input` and `bash/validate-a-number-before-arithmetic` hold what goes wrong in
those languages even for an agent that follows this rule.

Added in review (2026-12-26), not in the source: the general form. The source states the rule for
JavaScript.

## Further reading

- [Ruby, String#to_i](https://docs.ruby-lang.org/en/3.4/String.html#method-i-to_i): it reads only the leading characters as a number.

## In other rule sets

- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/workflows/settings-advanced.md#L96), in the steps of a settings dialog: "if the user types a value that is not
  a non-negative integer, the workflow MUST reject it, state which value was invalid"

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Settings - Strict numeric validation for user input
  origin: unknown
  backed_by: incident
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CODE_STANDARDS.md
  locator: User-Supplied Numeric Input
  origin: unknown
  backed_by: stated
```
