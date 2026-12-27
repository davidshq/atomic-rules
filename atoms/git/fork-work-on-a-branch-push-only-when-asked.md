---
number: 144
id: git/fork-work-on-a-branch-push-only-when-asked
title: Work on a fork goes on a branch, and is pushed only when asked
kind: rule
summary: Changes to a fork of someone else's project go on a branch, never its main branch, in that project's style; push and open pull requests only when the user asks.
scope: universal
applies_to: []
tags: [forks, upstream, pull-requests]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

When changing a fork of another project that will be offered back: work on a branch of the fork, never
on its main branch; write in that project's own style, not this one's; give each pull request a branch
of its own. Push, and open a pull request, only when the user asks.

Before starting, read the project's contribution guide, and look for its rules on work done with AI. Tell
the user what they ask for, such as disclosure or a sign-off that only a person may give.

## Why

The fork's main branch must stay able to follow the original. A pull request speaks for the user to
other maintainers, so the user decides when it is sent.

## Notes

Added in review (2026-12-23), not in the source: looking for the project's rules on work done with AI.

## Further reading

- [GitHub Docs, contributing to a
  project](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project):
  fork, work on a branch, then open a pull request.
- [Linux kernel, AI coding assistants](https://docs.kernel.org/process/coding-assistants.html): an example of such rules. An agent must not add
  `Signed-off-by`, and the human who submits is responsible for the review.

## In other rule sets

- [snarktank/ai-dev-tasks](../../research/7796--snarktank--ai-dev-tasks--2026-12-23.md)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: working rule 2, the fork bullet
  origin: unknown
  backed_by: stated
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/other-projects.md
  locator: rule 3, the fork tier
  origin: unknown
  backed_by: stated
```
