---
number: 297
id: testing/look-at-your-screenshots
title: Look at every screenshot you cite
kind: rule
summary: Capturing a screenshot is not verifying it; open and inspect each image before claiming states match or differ, and report what you saw.
scope: universal
applies_to: []
tags: [screenshots, verification, honesty]
params: {}
requires: []
conflicts: []
related:
  - testing/prove-ui-changes-with-screenshots
  - testing/match-state-before-comparing-screenshots
enforced_by: []
status: draft
---

## Rule

Before claiming that two states match or differ, or using an image as evidence, open it and look at it.

- Do not infer "identical" because the diff did not touch that template, and do not treat the absence
  of console errors as a substitute for seeing what rendered.
- Pixel-difference tools help find changes; they do not replace looking.
- When content differs because the scenario moved on (a different item each run), say so rather than
  calling it a match.
- Report each pair with its file paths and what you actually saw, and call out anything that looked
  wrong on either side.

## Why

A screenshot nobody opened may show a loading spinner, an error page or the wrong screen. Citing it as
proof turns a check that was never made into one that looks made.

## In other rule sets

- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/cursor-plugin/skills/impeccable/reference/new-work.md#L128), in a visual design guide:
  "open every image to catch blank, wrong, or half-loaded regions"
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/qa/sections/qa-patterns.md#L102) (part):
  "EVERY screenshot: the wrapper prints its `SAVED=` path; then Read it."

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/screenshot_review.md
  locator: Capture and verification, "Capturing a screenshot is not verifying it"
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Screenshots in pull requests, first bullet
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .agents/skills/branch-ui-diff/references/comparison-gallery.md
  locator: Verify and deliver
  origin: unknown
  backed_by: stated
```
