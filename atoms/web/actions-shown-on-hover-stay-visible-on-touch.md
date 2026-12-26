---
number: 413
id: web/actions-shown-on-hover-stay-visible-on-touch
title: Actions shown on hover stay visible on touch
kind: rule
summary: A control that appears only on hover is always visible on devices without hover, and appears on keyboard focus too.
scope: stack
applies_to: [web]
tags: [touch, css]
params: {}
requires: []
conflicts: []
related:
  - web/new-ui-meets-wcag-aa
  - web/native-elements-before-aria
  - web/check-rendered-visibility-not-presence
enforced_by: []
status: draft
---

## Rule

If a row or a card shows its buttons only on hover, show them all the time under `@media (hover:
none), (pointer: coarse)`, and also when anything in the row has keyboard focus (`:focus-within`).
Give them a large enough target on touch: at least 44 by 44 pixels.

Check it on a touch device or with the browser's touch emulation, not only in a narrow window: a
narrow window still has a mouse.

## Why

A phone cannot hover. The action is then missing for every touch user, without an error, and the
developer with a mouse never sees it.

## Variants

The source uses the `pointer: coarse` query alone.

## Notes

Added here, not in the source: `hover: none`, keyboard focus, and how to check.

## Further reading

- [MDN: hover media feature](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/hover): `none` means that
  the main input device cannot hover, or not conveniently.
- [WCAG: Target Size (Enhanced)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html): the
  source of 44 by 44 pixels. The [minimum](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)
  is 24 by 24, with exceptions.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/design-system.mdc
  locator: Traps lint does not catch, "hover-hidden actions stay visible"
  origin: unknown
  backed_by: stated
```
