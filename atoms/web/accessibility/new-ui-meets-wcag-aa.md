---
number: 439
id: web/new-ui-meets-wcag-aa
title: New UI meets WCAG AA and works by keyboard
kind: rule
summary: Every new piece of interface meets WCAG AA contrast, can be operated by keyboard alone, and labels its icon-only controls and form fields.
scope: stack
applies_to: [web]
tags: [accessibility, ui]
params: {}
requires: []
conflicts: []
related:
  - web/design-tokens-not-literals
  - web/errors-are-tied-to-their-field
enforced_by:
  - testing/axe-checks
status: draft
---

## Rule

New interface you add:

- meets WCAG AA contrast;
- can be reached and operated with the keyboard alone, with a visible focus indicator;
- gives every icon-only control an `aria-label`;
- gives every form field a visible label that is tied to it (`<label for>`, or a label around the field). A
  placeholder is not a label.

## Why

Accessibility is cheap to build in and expensive to retrofit, and agents produce icon buttons and
low-contrast hints readily. Stating a fixed bar turns "accessible" into something a reviewer can check.

## Seen in practice

On a second source's dark dashboard, the muted gray and red text colors failed AA contrast,
and lighter shades replaced them.

## Notes

The source also keeps an automated accessibility smoke test on a dialog in its end-to-end suite.

Added in review (2026-12-27), not in the sources: the labels of form fields.

## Further reading

- [WCAG: Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html): 4.5:1 for text,
  3:1 for large text.
- [WCAG: Focus Visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html): why the keyboard focus
  must be visible.

## In other rule sets

- [Nutlope/hallmark](../../../research/72350--Nutlope--hallmark--2026-12-23.md): "Visible focus, enough contrast"
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/shipping-and-launch/SKILL.md#L55) (part), in a launch checklist:
  "Color contrast meets WCAG 2.1 AA (4.5:1 for text)"
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-ux-designer/assets/experience-example-shadcn.md#L87) (part), in an example design document:
  "WCAG 2.2 AA across the responsive web surface."
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/96cb393334889490f551333ebbc0257852df712e/cli/assets/templates/base/quick-reference.md#L75) (part):
  "must not hide the keyboard-focused control (WCAG 2.2 AA)"
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/skill/reference/audit.md#L22) (part): "3=Good (WCAG AA mostly met, minor gaps)"

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: section 10 (server-rendered views first), fourth bullet
  origin: user
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/accessibility-standards.mdc
  locator: Core principles; Keyboard navigation; Color contrast
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/CHAT_LESSONS_KB.md
  locator: Dashboard - WCAG AA color contrast and focus visibility
  origin: unknown
  backed_by: incident
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/design-system/accessibility.md
  locator: Color and non-text cues; Focus visible; Verification checklist
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md
  locator: Icon Buttons Must Have Accessible Names; Visible Focus on All Interactive Elements; WCAG AA Contrast Requirements
  origin: unknown
  backed_by: stated
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/adr/0005-accessibility-implementation.md
  locator: Keyboard Navigation; Focus Indicators
  origin: unknown
  backed_by: stated
```
