---
number: 269
id: testing/axe-check-in-component-and-page-tests
title: An automated accessibility check in component and page tests
kind: guard
summary: Every new component or page test runs an axe scan on the loaded state and the right root; a disabled rule carries a TODO that says what to fix.
scope: stack
applies_to: [react]
tags: [accessibility, ui, silent-failures]
params:
  a11y_helper: the shared helper that runs the accessibility scan
requires: []
conflicts: []
related:
  - web/new-ui-meets-wcag-aa
enforced_by: []
status: draft
---

## Check

Each new component test and page test includes an automated accessibility scan (axe) through one
shared helper, `{{a11y_helper}}`.

- The scan runs on a loaded state, after async content has settled.
- For a dialog or a menu rendered in a portal, it scans the portaled element, found by its role. The
  test's own container does not hold it, and scanning that passes on empty content.
- A rule is switched off only for a known violation, in that one test, with a TODO that names the
  fix. The scan itself is never removed.

## Why

A scan in the tests catches missing labels, bad roles and skipped headings at the moment they are
written. The portal case matters because the wrong root makes the check pass without looking at
anything.

## Notes

A simulated DOM does not lay out the page, so axe cannot judge color contrast there. The source's
helper turns that rule off; contrast needs a check in a real browser.

## Further reading

- [Playwright: accessibility testing](https://playwright.dev/docs/accessibility-testing): many problems can only
  be found by hand, so a clean scan does not mean the page is accessible.
- [jest-axe](https://github.com/nickcolley/jest-axe): what the scan cannot check in a simulated DOM.

## In other rule sets

- [pbakaus/impeccable](../../../research/130167--pbakaus--impeccable--2026-12-23.md)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/accessibility-testing/SKILL.md#L38)
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/agents/accessibility-auditor.md#L128) (part)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/.kiro/skills/react-testing/SKILL.md#L1) (part)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/rules/accessibility-local-standards.mdc
  locator: Automated testing (vitest-axe); Requirements
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: testA11y with Simplified Mocks; testA11y Options Merge Order
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/dev/TESTING.md
  locator: Accessibility Testing
  origin: unknown
  backed_by: stated
```
