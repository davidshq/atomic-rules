---
number: 435
id: web/native-elements-before-aria
title: Native elements before ARIA
kind: rule
summary: Use the HTML element that has the behavior built in (`button`, `a href`, `nav`, `main`, `label`) before adding a role to a `div`.
scope: stack
applies_to: [web]
tags: [accessibility, html]
params: {}
requires: []
conflicts: []
related:
  - web/new-ui-meets-wcag-aa
  - web/dialogs-hold-the-focus-and-give-it-back
enforced_by: []
status: draft
---

## Rule

Something the user presses is a `button`, something that goes to another address is an `a` with an
`href`, and the parts of the page are `header`, `nav`, `main` and `footer`. Add a role to a `div`
only when no element fits, and then add the keyboard behavior as well. When a page has more than one
`nav`, give each its own label.

## Why

A native element brings its role, focus and keys with it. A role on a `div` announces a button that
Enter and Space do not press.

## Further reading

- [W3C: Using ARIA](https://www.w3.org/TR/using-aria/): the first rule is to use a native element where one
  fits.
- [W3C: Read Me First](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/): a role is a promise that the
  keyboard behavior is there as well.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/accessibility-engineering/SKILL.md#L83)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/design-lint.md#L266)
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/PRODUCT.md#L68)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/react-reviewer.md#L88) (part)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/aria-required-children/SKILL.md#L1) (part)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/ACCESSIBILITY_BEST_PRACTICES.md
  locator: Always Use Semantic HTML First; Landmark Regions with aria-labelledby
  origin: unknown
  backed_by: stated
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/adr/0005-accessibility-implementation.md
  locator: Semantic HTML
  origin: unknown
  backed_by: stated
```
