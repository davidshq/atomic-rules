---
number: 301
id: testing/match-state-before-comparing-screenshots
title: Match the state before comparing screenshots
kind: rule
summary: Before and after captures share viewport, sign-in, data, tabs and scroll, taken once the page settles; recapture mismatches before blaming the change.
scope: universal
applies_to: []
tags: [screenshots, visual-regression, comparison]
params: {}
requires: []
conflicts: []
related:
  - testing/look-at-every-screenshot-you-cite
  - testing/screenshot-tests-capture-only-fixture-controlled-content
enforced_by: []
status: draft
---

## Rule

For a before/after pair to show the change and nothing else:

- match the viewport size, the signed-in account, the data, the selected tabs, open panels, scroll
  position and pointer position;
- wait for loading indicators, count animations, scrolling and transitions to finish, and dismiss
  transient messages, on both sides. A success message can appear before the page settles;
- if a pixel diff shows many changed regions, or one covering most of the page, suspect mismatched
  state first. Account for each region as an intended change, a regression, or a mismatch to recapture.

Recapture a mismatched state before attributing its difference to the change.

## Why

Most "differences" in a careless comparison come from state, not code: a different scroll offset, a
half-finished animation, another user's data. Reporting them as effects of the change sends the
reviewer chasing nothing.

## Further reading

- [Playwright: visual comparisons](https://playwright.dev/docs/test-snapshots): what else changes an image, such
  as the operating system, the hardware and the browser version.

## In other rule sets

- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-commit-push-pr/references/visual-evidence.md#L35)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .agents/skills/branch-ui-diff/references/comparison-gallery.md
  locator: Capture isolated comparisons, fourth bullet
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/screenshot_review.md
  locator: Capture and verification, second bullet; the paragraph on diff boxes
  origin: unknown
  backed_by: stated
```
