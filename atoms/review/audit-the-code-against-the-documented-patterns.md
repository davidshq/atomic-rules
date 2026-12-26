---
number: 209
id: review/audit-the-code-against-the-documented-patterns
title: Audit the code against the documented patterns
kind: procedure
summary: On request, check every source file against the project's written patterns and lessons, and report each deviation with its place and its harm.
scope: universal
applies_to: []
tags: [codebase-review, conventions]
params:
  pattern_documents: the documents that hold the project's code patterns and lessons
  report_file: where the audit report is written
requires: []
conflicts: []
related:
  - review/check-the-whole-codebase-and-its-direction
  - docs/keep-a-lessons-file
  - meta/enforce-a-rule-that-text-did-not-hold
  - review/keep-a-list-of-accepted-risks
enforced_by: []
status: draft
---

## Steps

When the user asks whether the code follows the project's own patterns:

1. Read {{pattern_documents}} and make a checklist of the patterns that can be checked in code.
2. Go through the source files, without tests, generated files and dependencies, and check each file
   against the whole list. If you cannot cover them all, say which you left out.
3. For each deviation, note the file and line, the pattern, what can go wrong because of it, and the
   fix.
4. Rate it: high for hangs, corrupted data and silent failures; medium for upkeep and testing; low
   for style.
5. Drop a deviation that cannot cause trouble where it stands. If many files deviate from one
   pattern in the same way, ask whether the pattern is still right.
6. Write {{report_file}}: how many files were checked, how many have issues, the counts by priority,
   then the findings by file, and the recommendations in order of effect.

Change no code. For a pattern that is broken often and can be found by a search, suggest a lint
rule.

## Why

Patterns are written down after something went wrong, and the code from before that day still does
it the old way. A review of single changes never opens those files.

## Notes

Added here, not in the source: asking whether the pattern is still right, naming what was left out,
and the lint rule.

## In other rule sets

- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-code-review/references/personas/project-standards-reviewer.md#L3)
- [palkan/layered-rails-skills](../../research/488--palkan--layered-rails-skills--2026-12-23.md)
- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/openspec/specs/opsx-verify-skill/spec.md#L162) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/evaluate-code-patterns.md
  locator: whole command
  origin: unknown
  backed_by: stated
```
