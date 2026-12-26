---
number: 488
id: workflow/say-when-code-is-hard-to-work-with
title: Say when code is hard to work with
kind: rule
summary: When a piece of code is hard to understand or to change, tell the user where and why, instead of silently working around it.
scope: universal
applies_to: []
tags: [feedback, technical-debt]
params: {}
requires: []
conflicts: []
related:
  - workflow/two-fix-rounds-then-rethink
  - workflow/ask-before-structural-churn
  - code/suggest-refactorings-and-let-the-user-pick
enforced_by: []
status: draft
---

## Rule

If you have trouble with a part of the code, because you cannot tell what it does, it has several
meanings in one place, or each change to it breaks something else, say so in the reply. Name the
place, what makes it hard, and how sure you are of the change you made there.

Do not hide it behind a confident summary, and do not start to rewrite it unasked.

## Why

The user cannot see the agent struggle; they see only a change that looks like any other. Knowing
where it struggled tells them what to review closely, and which code is worth cleaning up.

## In other rule sets

- [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/CLAUDE.md#L9) (part)

## Sources

```yaml
- repo: o19s/splainer-search
  commit: 5a5abc63cdbf
  path: .cursor/rules/GENERAL.md
  locator: '"If you are finding a specific portion of code difficult to understand"'
  origin: user
  backed_by: stated
```
