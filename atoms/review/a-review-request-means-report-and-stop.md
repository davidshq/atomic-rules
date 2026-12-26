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

## In other rule sets

- [cloudflare/security-audit-skill](../../research/89867--cloudflare--security-audit-skill--2026-12-23.md)
- [DietrichGebert/ponytail](../../research/218829--DietrichGebert--ponytail--2026-12-23.md)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-simplify-code/SKILL.md#L52)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/canary/SKILL.md#L414)
- [github/spec-kit](../../research/156696--github--spec-kit--2026-12-23.md)
- [pbakaus/impeccable](../../research/130167--pbakaus--impeccable--2026-12-23.md)
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/claude-security/skills/claude-security/SKILL.md#L52) (part)
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/agents/gsd-ui-checker.md#L24) (part)
- [mcollina/skills](https://github.com/mcollina/skills/blob/80b0da77af6efaed18e8741d9905cac5b95ead08/skills/octocat/rules/security-advisory-lifecycle.md#L10) (part)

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
