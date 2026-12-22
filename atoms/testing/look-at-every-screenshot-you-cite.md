---
id: testing/look-at-every-screenshot-you-cite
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
sources:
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
