---
id: review/verify-a-finding-before-reporting-or-fixing-it
title: Verify a finding before reporting or fixing it
kind: rule
summary: 'Treat a review finding as a hypothesis: read the code around it, look for a guard that already handles it, and reproduce it with a test before fixing it.'
scope: universal
applies_to: []
tags: [findings, false-positives]
params: {}
requires: []
conflicts: []
related:
  - sourcing/reproduce-a-mechanism-before-asserting-it
  - review/findings-first-by-severity
  - testing/a-fix-lands-with-a-test-that-fails-without-it
enforced_by: []
status: draft
---

## Rule

A review finding, your own or another reviewer's, is a hypothesis.

- Before reporting it, read the code around it, follow the execution path and look for a guard or an
  early return that already handles the case. Report only what survives.
- Before fixing it, write a test that reproduces it. If no test can, say so and do not patch.
- Drop a finding that needs a situation the user will not realistically meet, unless the spec covers
  it. This does not hold for security: an attacker brings the unlikely situation about on purpose.
- Say whether the change introduced the problem or it was there before.

## Why

Findings are often recognized by pattern, not by reading: a division looks unguarded, a race looks
possible. A false one costs an investigation, and a fix for a bug that does not exist can add a real
one.

## Seen in practice

A review recorded a possible division by zero. The code returned early on empty input and also
checked the divisor.

## Variants

One source rules out, unless the spec says otherwise, races that need two actions within
milliseconds, memory use and performance.

## Notes

Added in review (2026-12-23), not in the source: the exception for security.

## Further reading

- [Code Review](https://code.claude.com/docs/en/code-review): Claude's review has a separate step that
  checks each finding against the code and drops false positives.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Building, "Review findings are hypotheses, not facts"
  origin: unknown
  backed_by: stated
  date: 2026-09-27
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: lesson 5, Verify Findings Before Documenting
  origin: unknown
  backed_by: incident
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .cursor/commands/pragverify.md
  locator: Process, steps 1 and 2
  origin: unknown
  backed_by: stated
```
