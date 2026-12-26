---
number: 150
id: git/no-agent-attribution
title: No agent attribution in commits or pull requests
kind: rule
summary: Never add a co-author trailer or any other line that credits the agent to a commit message or a pull request.
scope: personal
applies_to: []
tags: [commits, pull-requests]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

Never add a `Co-Authored-By:` trailer for the agent, a "generated with" line, or any other agent
attribution to a commit message or a pull request description.

## Why

The user is the author of record and answers for the commit. This is a preference; a project that
wants agent work labeled will decide the other way.

## Notes

A project that work is contributed to may require the use of AI to be disclosed. Its rule comes before
this preference there.

Added in review (2026-12-23), not in the source: the limit above.

## In other rule sets

- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/AGENTS.md#L14)
- [bmad-code-org/BMAD-METHOD](../../research/57262--bmad-code-org--BMAD-METHOD--2026-12-23.md)
- [mcollina/skills](https://github.com/mcollina/skills/blob/80b0da77af6efaed18e8741d9905cac5b95ead08/skills/octocat/SKILL.md#L114)
- [steipete/agent-scripts](https://github.com/steipete/agent-scripts/blob/f96095604b87c0541e02d8652237a6d79481a9a6/skills/fleet-maintenance/SKILL.md#L24)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/common/git-workflow.md#L12) (part)
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/CONTRIBUTING.md#L476) (opposite): every commit by an agent carries an `Assisted-by:` trailer that
  names it.
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/AGENTS.md#L32) (opposite): every pull request must name the model and the tools that
  produced it.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: Explicit Human Rules, rule 3
  origin: user
  backed_by: stated
```
