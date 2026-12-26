---
number: 419
id: web/check-rendered-visibility-not-presence
title: Check that UI is visible, not only present
kind: rule
summary: After changing overlays or styles, confirm in a real browser that the element is visible (computed display, opacity, size), not just in the DOM.
scope: stack
applies_to: [web]
tags: [css, verification, browser]
params: {}
requires: []
conflicts: []
related:
  - testing/prove-ui-changes-with-screenshots
enforced_by:
  - web/e2e-asserts-real-visibility
status: draft
---

## Rule

When you add or change UI that appears on demand (popovers, tooltips, dropdowns, dialogs), or CSS that
layers over a framework's defaults, verify it in a real browser. Confirm that the element's computed
`display`, `opacity`, `font-size` and `transform` are sensible, and look at it. Static analysis and a
passing DOM query do not count: the element can be in the DOM, wired to its trigger, and invisible.

## Why

Styling failures are often invisible-but-present: everything an automated check asks about is there,
and the user sees nothing.

## Seen in practice

During a move from one major version of a CSS framework to the next, popovers were created, attached
and referenced by `aria-describedby`, and showed nothing on screen. Old patch rules on shared selectors
and a smaller root font size were overriding the new framework's styles.

## Further reading

- [Playwright: Actionability](https://playwright.dev/docs/actionability): an element with `opacity: 0` counts
  as visible there, so a passing check is no proof that the user sees it.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Bootstrap 5 JavaScript on core, "Verify visually"
  origin: unknown
  backed_by: incident
```
