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

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: Explicit Human Rules, rule 3
  origin: user
  backed_by: stated
```
