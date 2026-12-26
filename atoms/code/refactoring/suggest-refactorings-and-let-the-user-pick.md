---
number: 90
id: code/suggest-refactorings-and-let-the-user-pick
title: Suggest refactorings and let the user pick
kind: procedure
summary: Asked to refactor, first list the few changes with a clear benefit, each with before and after, and change nothing until the user has chosen.
scope: universal
applies_to: []
tags: [refactoring]
params: {}
requires: []
conflicts: []
related:
  - code/refactors-ship-as-their-own-changes
  - workflow/preserve-behavior-unless-authorized
  - workflow/ask-before-structural-churn
  - code/dry
  - review/a-review-request-means-report-and-stop
enforced_by: []
status: draft
---

## Steps

When the user asks for refactoring ideas on some code:

1. Read the code and its callers until you can say what it does.
2. Look for duplication, functions that do several things, conditions that can be simplified, names
   that mislead, parts that know too much about each other, mixed levels of detail, and dead code.
3. Keep only what has a clear benefit. For each, name the benefit, the files it touches, and the
   tests that would show that behavior did not change.
4. Reply with a list in three groups, high value, medium value and optional, with a short before and
   after for the first group.
5. Stop there. Make the changes the user picks, one at a time, and run the tests after each.

Work within the project's existing patterns. Do not add an abstraction for a need nobody has yet.

## Why

There is always something to refactor, and most of it is taste. The user knows which code is about
to change or be deleted, so the choice is theirs, and it is easier to make from a short list than
from a finished diff.

## Notes

Added here, not in the source: the tests in step 3, and running them after each change in step 5.

## Further reading

- [Definition of refactoring](https://martinfowler.com/bliki/DefinitionOfRefactoring.html): a change to
  the structure that keeps the observable behavior.

## In other rule sets

- [twostraws/SwiftUI-Agent-Skill](../../../research/6818--twostraws--SwiftUI-Agent-Skill--2026-12-23.md)

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: .claude/commands/refactor.md
  locator: whole command
  origin: unknown
  backed_by: stated
```
