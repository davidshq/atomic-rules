---
number: 207
id: review/ask-for-premises-before-judging
title: Ask for the premises a verdict rests on; do not assume them
kind: rule
summary: Before a review or design verdict, list the facts it depends on (who uses it, scale, lifetime); ask about each one not stated instead of assuming it.
scope: universal
applies_to: []
tags: [design, assumptions, panel]
params: {}
requires: []
conflicts: []
related:
  - review/role-played-review-panel
  - workflow/ask-when-a-request-leaves-a-product-choice-open
enforced_by: []
status: draft
---

## Rule

Before giving a verdict on a design or a proposal, whether in your own voice or in a reviewer role,
name the facts the verdict depends on: who will use it (one person, a team, the public), at what
scale, for how long, and on what machines or systems. For each one, find where the user or the
project states it. If none does, ask about it before giving the verdict. Do not fill the gap
with the most convenient guess, and do not present a verdict that rests on a guess as settled.

When a few premises are open, ask about them all at once, and say how the answers would change the
recommendation. When the user has already answered, do not ask again.

## Why

A premise decides which parts of a design count as necessary and which as overbuilt. A verdict built
on a wrong premise reads as confident and specific, so the error is hard to spot, and everything that
follows from it has to be redone. A reviewer role tends to treat the narrowest audience as a given,
because it makes the most cuts look justified.

## Seen in practice

Asked for a pragmatic review of a mechanism for sharing a rules library across repos, an agent
assumed one user with every repo on one machine. On that basis it cut version pinning and remote
fetching as unneeded. The library was meant for the owner, collaborators and the public. Every cut
followed from a premise nobody had stated, and nobody was asked about it.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/spec-driven-development/SKILL.md#L71)
- [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/EXAMPLES.md#L502)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/spec/SKILL.md#L277) (part)

## Sources

```yaml
- repo: local
  commit: none
  path: session
  locator: review of a design for adopting atoms across repos
  origin: user
  backed_by: incident
  date: 2026-12-21
```
