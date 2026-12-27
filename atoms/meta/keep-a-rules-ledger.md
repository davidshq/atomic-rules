---
number: 168
id: meta/keep-a-rules-ledger
title: Keep rules short and their reasons in a ledger
kind: pattern
summary: Rules stay a few sentences; one ledger entry per rule file records what it prevents, what triggered it and where the detail lives.
scope: universal
applies_to: []
tags: [rules, provenance, context-budget]
params: {}
requires: []
conflicts:
  - meta/a-rule-carries-its-incident
related:
  - meta/state-the-rule-not-the-incident
  - meta/every-rule-records-who-and-when
  - meta/place-each-convention-by-when-it-must-fire
enforced_by: []
status: draft
---

## Rule

- Keep rules, skills and commands short: enough to prevent the failure, not exhaustive. An always-on
  rule is a few sentences, not a "Do / Don't / Why" essay.
- Keep one ledger document with an entry per rule file. When a rule is added or materially changed (a
  new prohibition, a removed clause, a changed scope), write its entry: what it prevents, what
  triggered it, and where the long-form detail lives. Wording fixes need no entry.
- If nobody can say what failure a rule prevents, that is evidence it should not ship.
- Mark gaps honestly: "why not yet recorded" means unsourced, not unmotivated; an entry reconstructed
  from the diff says it was inferred.

## Why

An always-on rule costs tokens and attention on every turn, forever, so its length is a standing cost.
"Keep rules short" only works if the reasoning has somewhere else to go. The ledger is also what stops a
slimming pass from cutting a clause whose reason nobody remembers.

## Seen in practice

After one slimming pass, the source restored several clauses, using the ledger to see why they had been
there.

## Notes

This conflicts with `meta/a-rule-carries-its-incident`, which keeps the incident in the rule's own
body. The source is not fully consistent itself: two of its newest rules still end with a dated
**Why** paragraph.

## Further reading

- [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988): in this study, rules files raised cost by over
  20% without generally raising success.

## In other rule sets

- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/write-skill/references/diet.md#L35) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/minimum-agent-instructions.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
  date: 2026-08-20
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: preamble and the minimum-agent-instructions entry
  origin: unknown
  backed_by: stated
```
