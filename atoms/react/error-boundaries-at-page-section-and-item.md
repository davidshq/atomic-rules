---
number: 201
id: react/error-boundaries-at-page-section-and-item
title: Error boundaries at the page, the section and the list item
kind: rule
summary: Wrap routes, major sections and repeated items in error boundaries, so that one bad record costs one card and not the page.
scope: stack
applies_to: [react]
tags: [errors, ui, structure]
params: {}
requires: []
conflicts: []
related:
  - code/errors-keep-their-cause-and-are-never-swallowed
enforced_by: []
status: draft
---

## Rule

Place error boundaries where the rest of the screen can go on without the part that failed: around
each route, around each major section, and around each item of a list that renders outside data.
Each fallback says what is missing and offers a way on, such as a retry.

A boundary catches errors thrown while rendering. It does not catch those in event handlers or async
code: handle these where they occur, or through the query's error state.

## Why

Without a boundary, an error in one component removes the whole page. With only one at the top, one
malformed record still takes down the list, and the user sees an error page instead of 49 good
items.

## Further reading

- [React: Component](https://react.dev/reference/react/Component): what an error boundary does not catch, with
  the one exception for async code: errors inside `startTransition` from `useTransition`.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/typescript-reviewer.md#L63)
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/debugging-and-error-recovery/SKILL.md#L260) (part)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/error-handling/references/rule.md#L3) (part)

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/react-standards.mdc
  locator: Error boundary patterns
  origin: unknown
  backed_by: stated
```
