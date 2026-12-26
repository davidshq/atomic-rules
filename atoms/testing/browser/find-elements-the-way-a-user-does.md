---
number: 284
id: testing/find-elements-the-way-a-user-does
title: Find elements the way a user does
kind: rule
summary: UI tests find elements by role and name, then by label or text; a test id is the last resort, and CSS classes are never used.
scope: stack
applies_to: [web]
tags: [selectors, accessibility]
params: {}
requires: []
conflicts: []
related:
  - testing/test-ids-change-with-the-interface
  - web/native-elements-before-aria
  - testing/wait-on-state-and-freeze-the-clock
  - testing/assert-outcomes-not-timer-steps
enforced_by: []
status: draft
---

## Rule

In component and browser tests, find an element by the first of these that works:

1. its role and accessible name (`getByRole("button", { name: "Save" })`);
2. its label, for a form field;
3. its visible text;
4. a test id, when nothing the user perceives is stable enough, for example in an interface that is
   shown in several languages.

Do not use CSS classes, tag paths or positions. Act through the library's user events, not by
calling handlers.

When an element cannot be found by role and name, suspect the page before the test: a screen reader
has the same problem.

## Why

Classes and nesting change with every restyling, and the tests break though nothing a user does has
changed. A query by role also fails when a button loses its name, which is a real defect.

## Variants

A second practice in this library's sources selects by a test attribute everywhere, and treats those
attributes as part of the interface.

## Further reading

- [Testing Library: about queries](https://testing-library.com/docs/queries/about/): the order in which to
  prefer the queries.
- [Playwright: locators](https://playwright.dev/docs/locators): the same advice for browser tests.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/react-testing/SKILL.md#L53)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/review-policy.md#L1331) (part)

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/testing-standards.mdc
  locator: Testing Library, Query priority; Playwright (E2E)
  origin: unknown
  backed_by: stated
```
