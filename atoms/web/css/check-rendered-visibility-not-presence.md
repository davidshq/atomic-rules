---
number: 419
id: web/check-rendered-visibility-not-presence
title: Check that UI is visible, not only present
kind: rule
summary: After changing overlays or styles, confirm in a real browser, and in its tests, that the element is visible (display, opacity, size), not just in the DOM.
scope: stack
applies_to: [web]
tags: [css, verification, browser, e2e]
params: {}
requires: []
conflicts: []
related:
  - testing/prove-ui-changes-with-screenshots
  - testing/checks-perform-the-key-action
enforced_by: []
status: draft
---

## Rule

When you add or change UI that appears on demand (popovers, tooltips, dropdowns, dialogs), or CSS that
layers over a framework's defaults, verify it in a real browser. Confirm that the element's computed
`display`, `opacity`, `font-size` and `transform` are sensible, and look at it. Static analysis and a
passing DOM query do not count: the element can be in the DOM, wired to its trigger, and invisible.

If the project has browser tests, have them open each kind of overlay and assert real visibility as well.
Playwright's `toBeVisible()` checks rendering, not DOM presence, but it passes at `opacity: 0`, so also
assert the computed opacity. For popovers, also assert display and size.

## Why

Styling failures are often invisible-but-present: everything an automated check asks about is there,
and the user sees nothing. Looking depends on someone remembering to look; a test catches the same
failure on every run.

## Seen in practice

During a move from one major version of a CSS framework to the next, popovers were created, attached
and referenced by `aria-describedby`, and showed nothing on screen. Old patch rules on shared selectors
and a smaller root font size were overriding the new framework's styles.

## Notes

Added in review (2026-12-23), not in the source: the opacity assertion for every overlay. The source has it
for popovers only.

Merged in review (2026-12-26): `web/e2e-asserts-real-visibility` was folded into this atom.

## Further reading

- [Playwright: Actionability](https://playwright.dev/docs/actionability): what counts as visible: a size above
  zero and no `visibility: hidden`. An element with `opacity: 0` counts as visible there, so a passing check
  is no proof that the user sees it.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Bootstrap 5 JavaScript on core, "Verify visually"
  origin: unknown
  backed_by: incident
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: test/playwright/core_smoke.spec.ts
  locator: header comment
  origin: unknown
  backed_by: incident
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: test/playwright/core_pages.spec.ts
  locator: header comment
  origin: unknown
  backed_by: incident
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Playwright E2E, Structure, popover_visibility.spec.ts
  origin: unknown
  backed_by: stated
```
