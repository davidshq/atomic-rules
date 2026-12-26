---
number: 493
id: workflow/track-significant-work-in-an-issue
title: Track significant work in an issue
kind: rule
summary: Before a significant change, look for its issue or ask whether to create one; when done, record what was and was not done, then close it.
scope: personal
applies_to: []
tags: [issues, tracking, handover]
params: {}
requires: []
conflicts: []
related:
  - workflow/file-the-issue-yourself-after-a-duplicate-search
enforced_by: []
status: draft
---

## Rule

- Before a significant code change, check whether an existing issue covers it. If none does, ask
  whether one should be created.
- When you finish work tied to an issue, update the issue with what was done, what was not, and what
  follows from it. Then close it, or say why it stays open.

## Why

The issue is where someone later looks for why a change was made and whether it was finished. An
issue closed without a note, or left open after the work is done, answers neither.

## Notes

`personal`: a project that tracks its work in files of the repo will decide the other way.
Commenting on or closing an issue is visible to others, so a project may want a yes for each one.

## In other rule sets

- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/CONTRIBUTING.md#L238) (part)

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/github-issue-lifecycle-standards.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
```
