---
number: 21
id: code/a-comment-that-claims-an-invariant-names-its-test
title: A comment that claims an invariant names its test
kind: rule
summary: When a comment says that something always or never happens, it names the test that would fail if it were false; without one, write the test or cut the claim.
scope: universal
applies_to: []
tags: [comments, invariants]
params: {}
requires: []
conflicts: []
related:
  - docs/describe-the-present-not-the-history
  - database/migration-comments-state-the-decision
  - sourcing/reproduce-a-mechanism-before-asserting-it
enforced_by: []
status: draft
---

## Rule

When a comment states an invariant ("this can never be empty", "always called first"), it names the
test that fails if the statement is false. If there is no such test, write one or remove the claim.

A comment describes what holds now. The story of past bugs is in the git history.

## Why

A well-argued comment convinces the next reader, and the next reviewer, that a property holds. When
it does not, the comment is what keeps the bug from being found.

## Seen in practice

Several defects sat beneath a careful comment that claimed the very property the code lacked. One
was in a fix made the same day, whose comment said that it could never misread its argument.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: docs/test-strategy.md
  locator: The rules, rule 2; Lessons from the defects, "Fixes regress too"
  origin: unknown
  backed_by: incident
  date: 2026-09-20
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Writing in the repo, last bullet
  origin: unknown
  backed_by: stated
  date: 2026-09-23
```
