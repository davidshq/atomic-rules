---
number: 463
id: workflow/a-ruled-out-concern-stays-out
title: A concern the user ruled out stays out
kind: rule
summary: Once the user has said a consideration does not apply to some kind of work, never count it as a cost or a reason there again.
scope: universal
applies_to: []
tags: [recommendations, scope]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

When the user rules that a consideration does not apply to a kind of work, record the ruling, and from
then on never count that consideration as a cost or a reason against a design there: not in a study, a
review or a reply. If it happens to come for free, it may be mentioned as a plus. Do not add a feature
or a restriction whose only purpose is to serve it.

## Why

An agent's defaults are conservative: keep compatibility, ease migration, avoid breaking anyone. When
the user has decided otherwise for good reason, each recommendation that quietly brings the concern
back has to be argued down again.

## Seen in practice

A project had reached parity with the system it replaced, and the user ruled that new features need
not stay compatible with it. The agent kept listing "the old system rejects this" as a cost of new
designs. Later it proposed two language features only to ease moving old programs to a new edition,
after the user had ruled migration out of that edition's design.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: working rule 20
  origin: user
  backed_by: incident
  date: 2026-12-08
```
