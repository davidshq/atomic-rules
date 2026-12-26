---
number: 61
id: code/no-translation-catalog-before-a-second-language
title: 'YAGNI: no translation catalog before a second language ships'
kind: rule
summary: Keep user-facing strings as plain code until a second language actually ships; do not build a translation catalog in advance.
scope: universal
applies_to: []
tags: [copy, ui, i18n, yagni]
params: {}
requires: []
conflicts: []
related:
  - code/centralize-shared-copy-not-every-label
  - code/yagni
enforced_by: []
status: draft
---

## Rule

Do not introduce a translation catalog, message keys or an i18n library until a second language is
actually going to ship. Until then, write user-facing strings as ordinary code, inline or in a shared
copy module where they must match across surfaces.

## Why

A catalog for one language adds a lookup between every string and the code that shows it, and buys
nothing. It also guesses at needs, such as plural rules and string formatting, that are better
decided when a real second language shows what they are.

## Notes

Added in review (2026-12-21), not in the source: the source has one bullet; the Rule's detail and the
Why were written in review.

## Further reading

- [Localization and internationalization](https://www.w3.org/International/questions/qa-i18n): the other
  side; preparing for other languages afterwards can be awkward and expensive.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/copy-centralization.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
  date: 2026-08-26
```
