---
number: 396
id: tooling/throwaway-screenshots-go-in-an-ignored-folder
title: Throwaway screenshots go in an ignored folder
kind: rule
summary: Save spot-check screenshots under one gitignored folder; never in the repo root or among the visual-test baselines.
scope: universal
applies_to: []
tags: [screenshots, scratch, cleanup]
params:
  scratch_screenshots: the gitignored folder for temporary screenshots
requires: []
conflicts: []
related:
  - testing/prove-ui-changes-with-screenshots
  - tooling/scratch-files-only-under-the-scratch-folder
enforced_by: []
status: draft
---

## Rule

Save screenshots taken for a quick look or for the chat under `{{scratch_screenshots}}`, which git
ignores. Never write them to the repo root, which is where browser tools put them by default. Images
that are meant to stay have their own homes: visual-test baselines beside their tests, documentation
figures under the docs.

## Why

Browser automation saves an image wherever it was started. Stray images get staged by accident, and
one saved among the baselines can pass for an approved reference.

## Variants

The source uses `tmp/screenshots/`.

## Further reading

- [Visual comparisons](https://playwright.dev/docs/test-snapshots): the baselines, unlike these, are
  committed and their changes reviewed.

## In other rule sets

- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/agents/gsd-ui-auditor.md#L101)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/rules/ai-local-standards.mdc
  locator: Post-commit UI verification, second paragraph
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/skills/post-commit-ui-browser/SKILL.md
  locator: Workflow, step 3, Screenshots
  origin: unknown
  backed_by: stated
```
