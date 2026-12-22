---
id: meta/occasion-procedures-live-in-a-skill
title: A procedure for one occasion lives in a skill
kind: pattern
summary: Put a recurring occasion's ordered steps in a skill, with one line in the root rules saying when to use it.
scope: universal
applies_to: []
tags: [skills, structure]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: AGENTS.md
    locator: 'working rule 7: "When a merge into main starts, use the skill release"'
    origin: user
    backed_by: stated
    date: 2026-12-06
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: .claude/skills/release/SKILL.md
    locator: opening paragraphs
    origin: unknown
    backed_by: stated
---

## Rule

Steps that apply only on one occasion (a release, a merge into the main branch, a migration) go in a
skill, not in the root rules file. The root file keeps one line: "When <occasion> starts, use the
skill `<name>`". The skill opens by saying that it has the standing of the project's rules, that all
of them still hold, and which of them matter most here, by name.

## Why

The steps of a release are long and are needed a few times a month; in the root file they cost every
session. In a skill they load when the occasion comes. The opening reminder is there because an agent
deep in a procedure forgets the rules that were stated elsewhere.

## Notes

In a tool without skills, a command or a document the root file points to does the same job.
