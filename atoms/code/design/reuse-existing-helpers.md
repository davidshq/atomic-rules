---
number: 81
id: code/reuse-existing-helpers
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
one almost fits, extend it rather than writing a second. Look first at where it is used, and keep its
behavior the same there.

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

Added in review (2026-12-27), not in the sources: keeping the existing uses the same.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-review-and-quality/SKILL.md#L61): "reuse the existing canonical helper instead of a near-duplicate"
- [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail-review/SKILL.md#L50): "the repo already has this helper (name the path)"
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/agents-digest/gstack-AGENTS.md#L18): "A helper, util, or pattern already in this repo."
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/lenses/lens-scripts-tests.md#L17) (part):
  "Check existing core and sibling helpers for the same operation."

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
