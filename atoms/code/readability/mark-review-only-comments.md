---
number: 53
id: code/mark-review-only-comments
title: Mark comments meant only for the reviewer, and remove them before merge
kind: rule
summary: A comment that explains the change to the reviewer starts with a fixed marker such as "PR:" and is deleted before the pull request merges.
scope: universal
applies_to: []
tags: [comments, review, pull-requests]
params:
  marker: the prefix for review-only comments
requires: []
conflicts: []
related:
  - code/kiss
  - docs/describe-the-present
enforced_by: []
status: draft
---

## Rule

A comment that explains the pull request to its reviewer (what the code did before, why it changed)
starts with `{{marker}}`, as in `# {{marker}}` or `// {{marker}}`. Remove every such comment before the
pull request merges: before you say a pull request is ready to merge, search its diff for `{{marker}}`
and report or remove what you find. Where a new commit dismisses an approval, remove them before asking
for the final approval. A comment without the marker is permanent, and describes the code
as it is.

## Why

Agents leave notes like "changed this to use the new helper" in the code. They help the reviewer once
and mislead every later reader. A marker keeps the useful note for review and makes it easy to find and
delete; a search for the marker before merge is enough.

## Variants

The source uses `PR:`.

## Notes

Added in review (2026-12-21), not in the source: the search of the diff for the marker before saying a
pull request is ready.

Added in review (2026-12-23), not in the source: removing the comments is a new commit, which can
dismiss an approval.

Corrected in review (2026-12-27): when to remove the comments, where a new commit dismisses an approval,
moved from these notes to the rule.

## Further reading

- [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches):
  the setting that dismisses an approval when new commits change the diff.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: section 9 (write code and comments a reviewer reads once), third bullet
  origin: user
  backed_by: stated
```
