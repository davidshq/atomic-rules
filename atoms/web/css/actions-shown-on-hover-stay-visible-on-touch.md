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

## In other rule sets

- [emilkowalski/skills](https://github.com/emilkowalski/skills/blob/82d613b20ae1ef6e8c1951232d8f8edabf784f95/skills/break-ui/CATALOG.md#L135)
- [nextlevelbuilder/ui-ux-pro-max-skill](../../../research/168473--nextlevelbuilder--ui-ux-pro-max-skill--2026-12-23.md)
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-ux-designer/assets/experience-example-shadcn.md#L79) (part)
- [earendil-works/pi](https://github.com/earendil-works/pi/blob/2792f475002666ecf0cc16ac97d1f8db976778cb/.pi/skills/p2-ui.md#L82) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/design-system.mdc
  locator: Traps lint does not catch, "hover-hidden actions stay visible"
  origin: unknown
  backed_by: stated
```
