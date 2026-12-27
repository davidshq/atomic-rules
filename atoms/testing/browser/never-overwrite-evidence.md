---
number: 309
id: testing/never-overwrite-evidence
title: Never overwrite evidence
kind: rule
summary: Each capture gets a fresh file name; never overwrite an earlier capture or delete the only half of a before/after pair; annotate copies, not originals.
scope: universal
applies_to: []
tags: [screenshots, evidence]
params: {}
requires: []
conflicts: []
related:
  - testing/record-only-the-coverage-actually-run
enforced_by: []
status: draft
---

## Rule

- Give each new capture a fresh path; a helper that appends `-2`, `-3` when the name is taken does
  this. Never write a capture over an earlier one.
- Never delete the only half of a before/after pair. Capture the "before" first, or keep the existing
  "after" until its matching "before" exists.
- Keep original images untouched. Draw highlights as an overlay or on a copy.
- At the end of a batch, reconcile every image taken in the session, earlier and intermediate ones
  included, and record any that were overwritten and cannot be recovered.

## Why

Evidence is worth something only if it is what was captured at the time. An overwritten screenshot
destroys the record of the earlier state, often the very state someone later needs to compare with.

## In other rule sets

- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/OVERLAY_BENCHMARK_CONTRACT.md#L115)
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/visual-companion.md#L120) (part)
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/cursor-plugin/skills/impeccable/reference/new-work.md#L128) (opposite): delete the earlier captures before taking new ones, so that
  none is older than the last edit.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/screenshot_review.md
  locator: Comparison baselines, first bullet; Capture and verification, "Never overwrite a capture"
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .agents/skills/branch-ui-diff/references/comparison-gallery.md
  locator: Make the change easy to find, "Preserve the original PNGs"
  origin: unknown
  backed_by: stated
```
