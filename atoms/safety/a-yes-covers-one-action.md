---
number: 223
id: safety/a-yes-covers-one-action
title: A yes covers one action
kind: rule
summary: Permission given for one command or one task does not carry over to the next one of the same kind.
scope: universal
applies_to: []
tags: [permissions]
params: {}
requires: []
conflicts: []
related:
  - git/commit-only-on-an-explicit-request
  - safety/ask-before-a-destructive-command
enforced_by: []
status: draft
---

## Rule

When the user allows something that the rules otherwise forbid (staging a file, spawning a subagent,
pushing), the yes covers that one command or that one task. Ask again the next time. Do not read a
past yes as a standing permission unless the user said it was one.

Approval of a plan covers that plan's steps only. A later "cleanup" that seemed implied by it is not
covered, and an earlier approval of a commit covered that commit.

A short yes covers the items it names ("do 1 and 3"), and a question about an option is not a yes to it.
Mention anything else you noticed in one line, and leave it.

## Why

The user said yes to a specific action they could see. The next one may differ in ways that matter to
them, and they have not seen it.

## Further reading

- [OWASP, excessive agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/): have a human
  approve high-impact actions before they are taken.

## In other rule sets

- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/claude-for-manufacturing/shared/approval-gates.md#L20):
  "An approval covers exactly the item that was shown, with its details."
- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/user-profiles.md#L19): "anything that leaves the machine or changes shared data needs its own yes"
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/capy/skill/gstack/captain.md#L22): "An answer covers the thread and scope it was asked for."
- [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/docs/WHY.md#L54) (part): "edits are applied one at a time after consent"

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: 'Explicit Human Rules, rule 1: "A yes covers that one command, not the next one"'
  origin: user
  backed_by: stated
  date: 2026-12-06
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: 'working rule 1: "Permission for one task does not carry over to the next"'
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/no-vm-mutation-without-permission.mdc
  locator: third paragraph
  origin: unknown
  backed_by: incident
  date: 2026-08-23
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/no-auto-commit.mdc
  locator: prior approval sentence
  origin: unknown
  backed_by: incident
  date: 2026-07-04
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Scope, "A short approval covers only the named items"
  origin: unknown
  backed_by: stated
  date: 2026-09-23
```
