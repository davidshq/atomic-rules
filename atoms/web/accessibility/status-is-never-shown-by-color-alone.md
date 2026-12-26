---
number: 455
id: web/status-is-never-shown-by-color-alone
title: Status is never shown by color alone
kind: rule
summary: Every status, error or change of state also has a text label or an icon with a name, so it reads without color.
scope: stack
applies_to: [web]
tags: [accessibility, color]
params: {}
requires: []
conflicts: []
related:
  - web/new-ui-meets-wcag-aa
enforced_by: []
status: draft
---

## Rule

Whatever color says, a word says too: a status has its label, an invalid field has a message
connected to it with `aria-describedby`. Check a new view once in grayscale.

## Why

Some users cannot tell the colors apart, and a screen reader does not read them at all.

## Notes

The check in grayscale was added in extraction.

## Further reading

- [WCAG: Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html): color must not be the only sign.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/references/accessibility-checklist.md#L155)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/flutter-reviewer.md#L175)
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/claude-for-manufacturing/skills/daily-production-report/reference/floor-schematic.md#L205)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/96cb393334889490f551333ebbc0257852df712e/cli/assets/templates/base/quick-reference.md#L321)
- [Nutlope/hallmark](https://github.com/Nutlope/hallmark/blob/04977e15f3dfd6ee4b74c887dac3eb52665d6c92/skills/hallmark/references/interaction-and-states.md#L15)
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/skill/reference/clarify.md#L76)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/form-validation/references/rule.md#L415) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/design-system/accessibility.md
  locator: Color and non-text cues; Forms and labels
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md
  locator: WCAG AA Contrast Requirements
  origin: unknown
  backed_by: stated
```
