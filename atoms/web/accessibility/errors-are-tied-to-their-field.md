---
number: 425
id: web/errors-are-tied-to-their-field
title: Errors are tied to their field
kind: rule
summary: Connect a field's error message with `aria-describedby`, set `aria-invalid` on the field, and announce an error that appears after an action.
scope: stack
applies_to: [web]
tags: [accessibility, forms]
params: {}
requires: []
conflicts: []
related:
  - web/ids-are-unique-per-instance
  - web/status-messages-are-announced
  - web/status-is-never-shown-by-color-alone
enforced_by: []
status: draft
---

## Rule

When a field is invalid, set `aria-invalid="true"` on it and point its `aria-describedby` at the
`id` of the message. Remove both when the error is gone. A message that appears after a submit gets
`role="alert"`. Do this once, in the shared field component.

## Why

A message beside the field is connected to it only for someone who sees both. A screen reader
otherwise reads the field and says nothing about the error.

## Further reading

- [WCAG technique ARIA21](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA21): marking a field that failed
  validation with `aria-invalid`.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/agents/accessibility-auditor.md#L28)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/frontend-a11y/SKILL.md#L431)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/96cb393334889490f551333ebbc0257852df712e/cli/assets/templates/base/quick-reference.md#L216)
- [Nutlope/hallmark](https://github.com/Nutlope/hallmark/blob/04977e15f3dfd6ee4b74c887dac3eb52665d6c92/skills/hallmark/references/interaction-and-states.md#L38)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/frontend-checklist-global/references/categories.md#L68)
- [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill/blob/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills/taste-skill/references/system.md#L201) (part)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md
  locator: Form Error Handling with ARIA
  origin: unknown
  backed_by: stated
```
