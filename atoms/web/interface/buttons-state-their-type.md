---
number: 414
id: web/buttons-state-their-type
title: Buttons state their type
kind: rule
summary: Write `type="button"` on every button that does not submit a form; without a type, a button inside a form submits it.
scope: stack
applies_to: [web]
tags: [html, forms]
params: {}
requires: []
conflicts: []
related:
  - web/native-elements-before-aria
enforced_by: []
status: draft
---

## Rule

Every `button` has a `type`: `submit` for the one that sends the form, `button` for all others. Set
`button` as the default in the shared button component.

## Why

The default type in HTML is `submit`. A "clear" or "close" button works alone, and sends the form on
the day someone places it inside one.

## Notes

The default in the shared component was added in extraction.

## Further reading

- [MDN: the button element](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button): in a
  form, `submit` is the default when the attribute is missing or not valid.

## In other rule sets

- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/frontend-checklist-global/SKILL.md#L43) (part)

## Sources

```yaml
- repo: davidshq/mac-curate
  commit: fad532efef24
  path: docs/DESIGN_REVIEW.md
  locator: 6. Some control semantics and accessibility details still need work
  origin: unknown
  backed_by: stated
```
