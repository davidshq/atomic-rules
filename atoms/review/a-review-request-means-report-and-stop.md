---
number: 206
id: review/a-review-request-means-report-and-stop
title: A review request means report and stop
kind: rule
summary: Asked to review, triage or suggest refactorings, return the findings and change nothing; the user decides which ones to act on.
scope: universal
applies_to: []
tags: [scope, permissions]
params: {}
requires: []
conflicts: []
related:
  - review/findings-first-by-severity
  - safety/a-yes-covers-one-action
  - review/verify-a-finding-before-reporting-or-fixing-it
enforced_by: []
status: draft
---

## Rule

When the user asks you to review changes, triage findings or suggest refactorings, return the
findings and stop. Do not edit source, tests, to-do files or documents as part of the review. The
user picks what to act on.

A fix is right in the same turn only when the user asked for one, for example "review and fix".

## Why

A review that also edits changes the thing under review: the user can no longer tell the findings
from the fixes, and has to review again. Some findings are wrong, and some that are right are not
worth acting on.

## Notes

A command that is defined to fix what it finds, such as `review/review-the-sessions-own-changes`, is
the user asking for the fixes. This rule covers a plain request for a review.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Scope, first bullet
  origin: unknown
  backed_by: stated
  date: 2026-09-23
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .cursor/commands/pragverify.md
  locator: opening paragraph; Anti-patterns, last bullet
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: .claude/commands/refactor.md
  locator: last paragraph
  origin: unknown
  backed_by: stated
```
