---
number: 211
id: review/findings-first-by-severity
title: A review leads with its findings, most severe first
kind: rule
summary: Report actionable findings first, ordered by severity, with file and line; if there are none, say so and describe what was checked.
scope: universal
applies_to: []
tags: [reporting]
params: {}
requires: []
conflicts: []
related:
  - review/role-played-review-panel
enforced_by: []
status: draft
---

## Rule

When asked to review code, look for bugs, errors, bad practices, regressions, lost functionality and
overengineering. Report actionable findings first, ordered by severity, each with a file and line where
possible. Put summaries and praise after them, if at all. If you find no issues, say so plainly and
describe what you verified, so that "no issues" can be weighed.

Prefer a few high-confidence findings, and say "no issues found" when that is honest. Without that
permission, review pressure manufactures low-value findings. A fast review still runs lint and the
affected tests, and lists a missing test as a finding.

## Why

The reader of a review wants to know what to fix. Findings buried under a summary of the change get
missed, and a bare "looks good" cannot be told apart from a review that did not look.

## Further reading

- [How to write code review comments](https://google.github.io/eng-practices/review/reviewer/comments.html):
  label how severe each comment is, so that the author knows what must change.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/mle-reviewer.md#L30)
- [alibaba/open-code-review](../../research/60339--alibaba--open-code-review--2026-12-23.md)
- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/.agents/skills/verify-openspec-docs/SKILL.md#L48)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/qm/sandbox/skills/gstack-review/SKILL.md#L33)
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/claude-security/skills/hosted/SKILL.md#L67) (part)
- [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/src/plugins/opencode/commands/caveman-review.md#L6) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Code reviews, last paragraph
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/code-review.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
  date: 2026-07-09
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/commands/review-code.md
  locator: whole command
  origin: unknown
  backed_by: stated
```
