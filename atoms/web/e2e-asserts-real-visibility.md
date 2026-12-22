---
id: web/e2e-asserts-real-visibility
title: End-to-end tests assert real visibility
kind: guard
summary: Browser tests for overlays assert real visibility with visibility matchers and computed styles, so present-but-invisible UI fails the suite.
scope: stack
applies_to: [web, playwright]
tags: [e2e, css, regressions]
params: {}
requires: []
conflicts: []
related:
  - testing/checks-perform-the-key-action
enforced_by: []
status: draft
sources:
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
---

## Check

The end-to-end suite opens each kind of overlay (dialog, dropdown, popover, tooltip) on the pages that
use them and asserts real visibility: Playwright's `toBeVisible()`, which checks rendering rather than
DOM presence, and for popovers, explicit computed-style assertions (display, opacity, size). A
regression that leaves an element present but invisible fails the suite.

## Why

The rule to look at the rendered result depends on someone remembering to look. A test that asserts
visibility catches the same failure on every run.

## Notes

The source's spec headers cite the rule as "CLAUDE.md trap #5", a numbering that no longer exists in
its rules file; the trap is now the "Verify visually" bullet. A reference to a rule by number breaks
when the rules are renumbered.
