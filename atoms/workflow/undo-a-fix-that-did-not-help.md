---
number: 495
id: workflow/undo-a-fix-that-did-not-help
title: Undo a fix that did not help
kind: rule
summary: When a change does not fix the problem, take it out before trying the next one, and reread the diff at the end for leftovers of failed attempts.
scope: universal
applies_to: []
tags: [debugging, diff-size]
params: {}
requires: []
conflicts: []
related:
  - writing/smallest-diff-no-churn
  - safety/never-discard-changes-you-did-not-make
  - code/remove-debug-code
enforced_by: []
status: draft
---

## Rule

When a change you made while debugging does not fix the problem, take it out before you try the next
idea, unless it is worth having for its own sake. Undo only your own edits, by reversing them, never with
`git checkout` or `git restore`: they also remove the file's other changes that are not staged.

When the problem is solved, reread the whole diff and remove what the failed attempts left behind:
extra guards, renamed variables, refactorings that nothing needs. An idea worth keeping goes to the
list of later improvements, not into this change.

## Why

Failed attempts pile up unnoticed. The final diff then holds one line that fixes the bug and many
that do not, and nobody can tell which is which.

## Notes

Added in review (2026-12-27), not in the sources: how to undo the edits.

## In other rule sets

- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/ios-fix/SKILL.md#L103), in a skill for iOS bugs:
  "If the bug visibly persists, the fix didn't work - revert"
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/workflows/audit-fix.md#L172): "Failed fixes are reverted cleanly (no partial changes left)"

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/project-conventions.mdc
  locator: '"If a change does not fix the problem, revert it"'
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/code-review.md
  locator: '"In the process of debugging..."'
  origin: user
  backed_by: stated
- repo: davidshq/chronicle
  commit: 454d9554bbd1
  path: .claude/commands/code-review.md
  locator: '"In the process of debugging..."'
  origin: user
  backed_by: stated
```
