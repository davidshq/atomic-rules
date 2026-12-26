---
number: 180
id: meta/state-the-rule-not-the-incident
title: State the rule, not the incident
kind: pattern
summary: A rule added after something went wrong states the rule and, if needed, why it holds; leave out dates, counts and the story of the occurrence.
scope: personal
applies_to: []
tags: [rationale, documentation]
params: {}
requires: []
conflicts:
  - meta/a-rule-carries-its-incident
related:
  - docs/describe-the-present-not-the-history
enforced_by: []
status: draft
---

## Rule

When you add a rule to a document because something went wrong, write the rule and, if it is not
obvious, why it holds. Do not write an account of the occurrence: its date, how many records it
affected, "this bit us on...".

Keep a detail of the instance only when it carries weight: when it teaches an edge case that the rule
alone would not convey.

## Why

Specifics like a count of leaked records or a timestamp go stale as soon as the state they describe
changes. A later reader cannot check them, and they read as clutter around the rule.

## Notes

This is `personal`: it conflicts with `meta/a-rule-carries-its-incident`, which another careful
maintainer chooses so that the rule's purpose and edges stay visible. The two agree that a non-obvious
reason belongs with the rule; they differ on whether the story of what happened does.

## In other rule sets

- [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/prompt-audit.md#L229)
- [bmad-code-org/BMAD-METHOD](../../research/57262--bmad-code-org--BMAD-METHOD--2026-12-23.md)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/write-skill/SKILL.md#L92)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/.agents/skills/ce-skill-work/SKILL.md#L24) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Documentation, "State the rule, not the incident"
  origin: unknown
  backed_by: stated
```
