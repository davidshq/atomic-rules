---
number: 213
id: review/pr-screenshots-for-visible-changes
title: A pull request that changes what users see carries screenshots
kind: procedure
summary: For a visible change, capture before/after pairs against the merge-base, put them in the pull request without committing images, or state "No UI changes".
scope: universal
applies_to: []
tags: [pull-requests, screenshots, ui]
params:
  capture_dir: where captures are saved
requires: []
conflicts: []
related:
  - testing/prove-ui-changes-with-screenshots
  - testing/look-at-every-screenshot-you-cite
enforced_by: []
status: draft
---

## Steps

When you open a pull request whose diff changes anything a user sees (templates, styles, scripts that
render UI, navigation links, flash and validation messages):

1. Capture the changed screens. "Before" is the merge-base with the main branch, not the previous
   commit; "after" is the branch as it stands, uncommitted changes included. A changed screen gets a
   before/after pair; a new screen gets only an "after", labeled as new.
2. Open and check every image before using it.
3. Put them in the pull request's screenshots section: the template's, or a "Screenshots" heading you add
   if there is no template. Recent versions of `gh` upload them with `gh pr create --attach <file>` or
   `gh pr edit --attach <file>`. If the tooling cannot upload images, do not commit screenshots to the
   branch or push them to another branch. Write a placeholder for each image in the body with a one-line
   caption, and give the user the absolute path of each file under {{capture_dir}} to drag into the
   description.
4. If the diff changes nothing visible, write "No UI changes" in that section rather than leaving it
   empty. Do not force screenshots for a backend-only change.

## Why

A reviewer cannot judge a visual change from a diff of CSS. Comparing against the merge-base shows
everything the branch changes, not just its last commit. Images committed to get around an upload limit
stay in the history for good.

## Variants

In the source, `gh` could not yet upload images; the captures live in a gitignored `.playwright-mcp/<topic>/`.

## Notes

Corrected in review (2026-12-23): the source says that `gh` cannot upload images; it now can.

## Further reading

- [gh pr create](https://cli.github.com/manual/gh_pr_create): `--attach` uploads an image or a video.

## In other rule sets

- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/antfu-create-pr/references/visual-evidence.md#L1)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-commit-push-pr/references/visual-evidence.md#L9)
- [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill/blob/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/CONTRIBUTING.md#L3)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Screenshots in pull requests
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/screenshot_review.md
  locator: Branch comparison workflow
  origin: unknown
  backed_by: stated
```
