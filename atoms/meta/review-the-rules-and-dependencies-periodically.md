---
number: 175
id: meta/review-the-rules-and-dependencies-periodically
title: Review the rules and the dependencies periodically
kind: procedure
summary: On a schedule, check that rules, commands and docs still match the codebase, and that dependencies are current and safe to update.
scope: universal
applies_to: []
tags: [maintenance, dependencies, drift]
params:
  interval: how often the review runs
requires: []
conflicts: []
related:
  - tooling/scheduled-dependency-audit
  - testing/smoke-test-the-app-after-a-dependency-bump
enforced_by: []
status: draft
---

## Steps

On a schedule, for example every {{interval}}, or between releases:

1. Read the rules files, skills and commands against the code. List each one that names a file,
   command or pattern that no longer exists, or that the code no longer follows.
2. Check the reference documents the rules point to in the same way.
3. List outdated and unused dependencies. For each update worth taking, read the release notes for
   breaking changes before proposing it.
4. Check the security basics that drift: user input rendered without escaping, queries built from
   strings, vulnerable packages.
5. Report the findings with a proposal for each. Change nothing until the user has picked.

## Why

Rules are written when something goes wrong, and nothing prompts anyone to look at them again. A
stale rule is worse than a missing one: the agent follows it, or learns that the rules can be
ignored.

## Notes

Added here, not in the source: reporting before changing anything.

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/commands/monthly-review.md
  locator: whole command
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/commands/recurring-checks.mdc
  locator: whole command
  origin: unknown
  backed_by: stated
```
