---
id: meta/state-each-rule-once
title: State each rule once, and link to it elsewhere
kind: rule
summary: Before adding a rule, search the existing rules files and guides; if it is there, link to it, and if it is not, write it in one place only.
scope: universal
applies_to: []
tags: [structure, duplication]
params: {}
requires: []
conflicts: []
related:
  - meta/human-guides-own-shared-conventions
  - meta/plans-name-standing-rules-once
  - docs/one-home-per-kind-of-information
enforced_by: []
status: draft
sources:
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: AGENTS.md
    locator: Scope and change control, "Check the existing rules first so each rule is stated once"
    origin: unknown
    backed_by: stated
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: openspec/config.yaml
    locator: header comment and context, "link to them rather than restating them here"
    origin: unknown
    backed_by: stated
---

## Rule

Before adding a rule to any rules file, skill, guide or tool config, search the existing ones for it.

- If it is already stated, link to that place instead of writing it again. Extend the original if the
  new case needs more.
- If it is new, write it in the one place it belongs, and link to it from anywhere else that needs it.
- A file that points at others for its rules says which one wins when they disagree.

## Why

Two copies of a rule drift apart as each is edited on its own, and an agent follows whichever copy it
happened to read. One copy has one place to review and one place to fix.
