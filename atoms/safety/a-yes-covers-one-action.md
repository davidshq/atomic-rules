---
id: safety/a-yes-covers-one-action
title: A yes covers one action
kind: rule
summary: Permission given for one command or one task does not carry over to the next one of the same kind.
scope: universal
applies_to: []
tags:
- permissions
requires: []
conflicts: []
related: []
enforced_by: []
params: {}
status: draft
sources:
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: 'Explicit Human Rules, rule 1: "A yes covers that one command, not the next one"'
  origin: user
  backed_by: stated
  date: '2026-12-06'
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: 'working rule 1: "Permission for one task does not carry over to the next"'
  origin: unknown
  backed_by: stated
---

## Rule

When the user allows something that the rules otherwise forbid (staging a file, spawning a helper,
pushing), the yes covers that one command or that one task. Ask again the next time. Do not read a
past yes as a standing permission unless the user said it was one.

## Why

The user said yes to a specific action they could see. The next one may differ in ways that matter to
them, and they have not seen it.
