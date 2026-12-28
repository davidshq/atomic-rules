---
number: 518
id: review/what-not-to-flag
title: Leave out what a review should not flag
kind: rule
summary: A review leaves out what the linter reports, matters of taste, warnings silenced on purpose, and old problems, except a serious one, which gets a line apart.
scope: universal
applies_to: []
tags: [findings, false-positives]
params: {}
requires: []
conflicts: []
related:
  - review/verify-findings
  - review/findings-first-by-severity
  - review/keep-a-list-of-accepted-risks
enforced_by: []
status: draft
---

## Rule

When you review a change, do not report:

- what the project's linter, formatter or type checker reports, if the project runs them;
- a matter of taste that no rule of the project settles;
- a warning that the code silences on purpose, with a reason beside it;
- code that looks wrong and is right, once you have checked it;
- a problem that was there before the change. If it is serious, such as a security hole or lost data, name
  it in one line, apart from the findings.

When a finding says that the change breaks a rule of the project, quote the rule and say where it is. If you
cannot quote it, it is not a finding of that kind.

This is for the review of a change. When the user asks for a review of the whole codebase, old problems are
what they asked for.

## Why

Each finding costs the author a look and a decision. When most of them are small or not about the change, the
author stops reading closely, and misses the one that matters.

## Notes

The first source also leaves out missing tests and general security concerns. This atom does not:
`review/findings-first-by-severity` lists a missing test as a finding.

## Sources

```yaml
- repo: anthropics/claude-plugins-official
  commit: c9308d8f85c0
  path: plugins/code-review/commands/code-review.md
  locator: the list of false positives after the steps
  origin: unknown
  backed_by: stated
- repo: mitsuhiko/agent-stuff
  commit: 0865c849befd
  path: extensions/review.ts
  locator: the review guidelines, "not pre-existing bugs"
  origin: unknown
  backed_by: stated
```
