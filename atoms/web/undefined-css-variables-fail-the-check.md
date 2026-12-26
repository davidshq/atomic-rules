---
number: 461
id: web/undefined-css-variables-fail-the-check
title: Undefined CSS variables fail the check
kind: guard
summary: A script fails when code writes var(--name) for a custom property no stylesheet defines; the browser drops such a declaration without any error.
scope: stack
applies_to: [web]
tags: [css, tokens, silent-failures]
params: {}
requires: []
conflicts: []
related:
  - web/design-tokens-not-literals
  - web/check-rendered-visibility-not-presence
enforced_by: []
status: draft
---

## Check

A script collects every custom property declared across the stylesheets and every `var(--name)` written
from scripts or components, with or without a fallback, and fails on a name that is used but never
declared. CI runs it.

## Why

An undefined custom property does not fail loudly: the declaration becomes invalid when computed, the
browser drops it, and the element quietly falls back.

## Seen in practice

Two styles still used names from before a token rename; one left a filled shape fully transparent and the
other drew labels black on black in the dark theme. Nothing threw, logged or failed a test. Only reading
the computed style showed it.

## Further reading

- [Stylelint: no-unknown-custom-properties](https://stylelint.io/user-guide/rules/no-unknown-custom-properties/):
  a ready-made check for stylesheets. It does not cover names written in scripts.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: scripts/verify-css-custom-properties.mjs
  locator: header comment
  origin: unknown
  backed_by: incident
```
