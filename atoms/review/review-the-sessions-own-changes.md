---
number: 216
id: review/review-the-sessions-own-changes
title: Review the session's own changes
kind: procedure
summary: At the end of a session, reread the whole diff for bugs, lost functionality and leftovers, run type check, lint and format, and report with a verdict.
scope: universal
applies_to: []
tags: [regressions, diffs, lint]
params: {}
requires: []
conflicts: []
related:
  - review/findings-first-by-severity
  - testing/run-the-commit-hook-checks-before-handing-over
enforced_by: []
status: draft
---

## Steps

When the user asks for a review of this session's changes:

1. List the changed files from git, new and deleted ones included, and keep to those this session
   changed.
2. Run the type check, the linter and the format check. The linter does not replace the type check:
   it misses missing exports and most type errors.
3. Read the full diff. Look at every removed line for functionality lost by accident, then for
   missing error handling, dead code, debug output and code in the wrong layer.
4. Check that new behavior has tests, and that the documents and the changelog say what is now true.
5. Fix what is clearly wrong. Report the rest: path, severity and proposed fix for each, and a
   verdict of pass, needs attention or fail.
6. If the user said not to run tests, do not run them, and say in the report that they were not run.

## Why

After a long session, the agent remembers what it meant to change, not what it changed. Rereading
the diff finds the deleted branch, the leftover log line and the file that was only half converted.

## Variants

A second source reports minor findings in chat, and writes a document only when they are many or
serious.

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/commands/review-session-changes.md
  locator: whole command
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/commands/no-tests-review.md
  locator: whole command
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/commands/quick-review.md
  locator: whole command
  origin: unknown
  backed_by: stated
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: .cursor/skills/review-changes/SKILL.md
  locator: whole skill
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/code-review.md
  locator: whole command
  origin: user
  backed_by: stated
- repo: davidshq/chronicle
  commit: 454d9554bbd1
  path: .claude/commands/code-review.md
  locator: whole command
  origin: user
  backed_by: stated
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .cursor/commands/review-code.md
  locator: whole command
  origin: user
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: .claude/commands/review.md
  locator: whole command
  origin: unknown
  backed_by: stated
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: .cursor/commands/review-code.md
  locator: whole command
  origin: user
  backed_by: stated
- repo: davidshq/chatgpt-better
  commit: a4327bf3a35e
  path: .cursorrules
  locator: last bullet
  origin: user
  backed_by: stated
- repo: davidshq/ruledex-store
  commit: 0b354060d794
  path: osc/hello-ltr/.cursor/commands/review-code-changes.md
  locator: whole command
  origin: user
  backed_by: stated
- repo: o19s/splainer-search
  commit: 5a5abc63cdbf
  path: .cursor/rules/GENERAL.md
  locator: '"Review your code for errors"'
  origin: user
  backed_by: stated
```
