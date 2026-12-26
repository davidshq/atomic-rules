---
number: 131
id: docs/record-the-lessons-of-a-session
title: Record the lessons of a session
kind: procedure
summary: At the end of a session, pick the few things that were hard or will come up again, and write each into the document where it will be read.
scope: universal
applies_to: []
tags: [lessons, retrospective]
params:
  lessons_file: the file that holds the project's lessons
requires: []
conflicts: []
related:
  - docs/keep-a-lessons-file
  - meta/rules-live-in-the-repo-not-agent-memory
  - meta/state-each-rule-once
  - docs/write-up-a-hard-problem-while-solving-it
  - meta/enforce-a-rule-that-text-did-not-hold
enforced_by: []
status: draft
---

## Steps

When the user asks what can be learned from this session:

1. Go back over it and list what took more than one attempt, what the user corrected, and what
   turned out to be different from what the code or the docs said.
2. Keep an item only if it is likely to come up again, or if it should be applied across the
   codebase. "Nothing this time" is a good answer.
3. Search the existing documents for each one. If it is there, improve that entry; if it was there
   and did not help, say so.
4. Write the rest where someone with the same problem will look: a pitfall in {{lessons_file}}, a
   detail of one area in the guide for that area, a standing instruction in the rules file. Give the
   symptom, the cause and what to do.
5. If a lesson applies to existing code, list the places that still have the problem. Do not fix
   them now.
6. Reply with what you recorded and where.

## Why

What a session found out is gone when it ends. Asked at the end, the agent still has the failed
attempts in view, and they are the part that a finished diff does not show.

## Notes

The sources are a paragraph and a pointer. Steps 1, 3 and 5 were spelled out here.

## In other rule sets

- [EveryInc/compound-engineering-plugin](../../research/26547--EveryInc--compound-engineering-plugin--2026-12-23.md)
- [mattpocock/skills](../../research/356190--mattpocock--skills--2026-12-23.md)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/the-longform-guide.md#L84) (part)
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/shapes/memory-agent/assets/HOW-I-REMEMBER-template.md#L36) (part)
- [emilkowalski/skills](https://github.com/emilkowalski/skills/blob/82d613b20ae1ef6e8c1951232d8f8edabf784f95/skills/ask-emil/SKILL.md#L33) (part)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/CONTRIBUTING.md#L53) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/lessons-learned.md
  locator: whole command
  origin: user
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/skills/chat-lessons/SKILL.md
  locator: whole skill
  origin: unknown
  backed_by: stated
```
