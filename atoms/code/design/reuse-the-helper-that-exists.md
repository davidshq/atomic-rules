---
number: 81
id: code/reuse-the-helper-that-exists
title: Reuse the helper that already exists
kind: rule
summary: Before writing a parameter cast, permission check, formatting helper or similar, search the project's shared helpers for one and use it.
scope: universal
applies_to: []
tags: [reuse, style]
params:
  helper_dirs: where the project keeps shared helpers
requires: []
conflicts: []
related:
  - code/follow-an-existing-pattern-and-name-it
enforced_by: []
status: draft
---

## Rule

Before writing a parameter conversion, a permission check, a sharing step, a formatting helper or any
other small utility, search {{helper_dirs}} for one that already does it, and use it. If an existing
one almost fits, extend it rather than writing a second.

## Why

Agents write a fresh helper more readily than they search for one, and each duplicate handles the
edge cases slightly differently. A reviewer then has to spot that the new code reimplements something,
which is one of the most common review comments.

## Variants

The source uses controller concerns, model concerns and view helpers; boolean request parameters always
go through one named helper instead of string comparison.

## Notes

The style guide this comes from says it collects the review points that come up most often on pull
requests, which is the reason for `origin: user`.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: 1. Reuse the helper that already exists
  origin: user
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Code Style, boolean-param helper bullet
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: lesson 6, Check for Code Duplication Across Files
  origin: unknown
  backed_by: incident
  date: 2025-12-31
```
