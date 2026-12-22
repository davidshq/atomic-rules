---
id: sourcing/classify-outside-code-by-what-may-be-taken
title: Say for each outside project what may be taken from it
kind: rule
summary: List each outside codebase the project touches with a tier (reference only, small pieces, or a fork contributed back) and the license reason for it.
scope: universal
applies_to: []
tags: [licenses, third-party]
params:
  tiers: each outside project, its tier and the reason
requires: []
conflicts: []
related:
  - git/fork-work-on-a-branch-push-only-when-asked
  - sourcing/dependency-license-policy-in-ci
enforced_by: []
status: draft
---

## Rule

Code from other projects, by tier:

{{tiers}}

The tiers mean:

- **Reference only, nothing copied.** No code, grammar, snippets, help text or fixtures. Reading it to
  see how a problem was approached is fine.
- **Small pieces may be taken.** A self-contained helper, test or fixture may be copied when it saves
  time, provided it is read in full, fits the design here, and anything it asserts is checked against
  the real system.
- **A fork we change and contribute back.** Changes are made in the fork and offered to its project.
  None of its code is copied here.

## Why

An agent that has read a neighboring codebase will reproduce it. Whether that is allowed depends on
the license and on whether its design is one to follow, and the agent cannot tell either from the
code. Stating the tier with its reason (a copyleft license, an unchecked license, an unsound design)
decides it once.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/other-projects.md
  locator: rule 3
  origin: user
  backed_by: stated
  date: 2026-10-03
```
