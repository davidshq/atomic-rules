---
number: 432
id: web/ids-are-unique-per-instance
title: Element ids are unique for each instance
kind: rule
summary: A component that needs an `id` generates one for each instance, so two copies on a page never share it.
scope: stack
applies_to: [web, react]
tags: [accessibility, html]
params: {}
requires: []
conflicts: []
related:
  - web/new-ui-meets-wcag-aa
enforced_by: []
status: draft
---

## Rule

Do not write a fixed `id` in a component that can appear more than once. Generate it for each
instance (`useId` in React), and use the same value for `htmlFor`, `aria-labelledby` and
`aria-describedby`.

## Why

With two equal ids, a label belongs to the first element that has the id. A click on the second
label then moves to the wrong field, and a screen reader reads the wrong name.

## Notes

The source uses its component library's own generator; `useId` was added in extraction.

## Further reading

- [React: useId](https://react.dev/reference/react/useId): generating ids for accessibility attributes.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/vue-patterns/SKILL.md#L419)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/duplicate-id-active/references/rule.md#L33)

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: How to generate ids?
  origin: unknown
  backed_by: stated
```
