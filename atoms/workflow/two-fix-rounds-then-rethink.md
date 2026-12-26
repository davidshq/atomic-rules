---
number: 494
id: workflow/two-fix-rounds-then-rethink
title: After two rounds of fixes, stop patching
kind: rule
summary: Allow at most two review-and-fix rounds per change; if a third still finds real bugs, stop and propose simplifying, cutting scope or reverting.
scope: universal
applies_to: []
tags: [debugging, review-rounds]
params: {}
requires: []
conflicts: []
related:
  - workflow/fix-forward-ask-before-rollback
  - workflow/undo-a-fix-that-did-not-help
enforced_by: []
status: draft
---

## Rule

Do at most two rounds of review and fix on one change. If a third round still finds real bugs, or a
fix breaks something else, stop patching. Say so, and propose a simpler design, a smaller scope or a
revert.

After two failed corrections of the same thing, recommend a fresh session that starts from a written
spec.

## Why

Bugs that keep appearing after fixes say that the design is wrong for the problem, and each patch
makes the design harder to see. A long session also fills with failed attempts that steer the next
one.

## Seen in practice

Several of the defects found in one day had been introduced by that same day's fixes.

## Variants

Another source has the agent search the web for the problem after two failed attempts, instead of
trying a third idea of its own.

## Further reading

- [Best practices](https://code.claude.com/docs/en/best-practices): after two failed corrections, a clean
  session with a better prompt works better than a third.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Building, "At most two review-and-fix rounds per change"
  origin: unknown
  backed_by: stated
  date: 2026-09-27
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: docs/test-strategy.md
  locator: Lessons from the defects, "Fixes regress too"
  origin: unknown
  backed_by: incident
  date: 2026-09-20
- repo: davidshq/iforgot2
  commit: 5772a58fa856
  path: .cursor/rules/general.mdc
  locator: '"If you fail at fixing an issue 2 times"'
  origin: user
  backed_by: stated
```
