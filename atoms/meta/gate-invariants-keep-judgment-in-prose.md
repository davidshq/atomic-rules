---
id: meta/gate-invariants-keep-judgment-in-prose
title: Gate invariants, keep judgment in prose
kind: rule
summary: If a convention can be checked without knowing intent, write a gate instead of a rule and watch it fail; rules are for what needs the user's intent.
scope: universal
applies_to: []
tags: [rules, enforcement, gates]
params: {}
requires: []
conflicts: []
related:
  - meta/enforce-a-rule-that-text-did-not-hold
  - testing/prove-a-new-check-can-fail
  - meta/place-each-convention-by-when-it-must-fire
  - tooling/gate-on-an-allowlist-of-expected-findings
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/adr/0052-agent-rules-as-versioned-code.md
    locator: Decision, when it should be a gate, a rule, or neither; Consequences
    origin: unknown
    backed_by: stated
    date: 2026-08-15
---

## Rule

- **Invariant:** checkable from code, config or the live system without knowing what anyone intended.
  Write the gate, not a rule. Then write the case that makes it fail and watch it fail. Derive the
  gate's data from the artifact it governs, and prefer the live system's state to scanning source text.
- **Judgment:** the check would need to know what the user wanted (did they ask for this commit, may this
  control go). Keep a short rule; a gate here is noise.
- Once a gate covers a rule, cut the rule's prose down to one line that names the gate, so an agent that
  meets a refusal knows it is the rule at work. Do not keep both a full rule and a gate.
- A gate must actually run, in a hook or CI. An unreachable check is worse than none, because it looks
  like coverage, and a gate that raises false alarms teaches people to bypass it.

## Why

Prose that encodes a yes-or-no fact asks someone to re-derive the answer under time pressure. A gate
also leaves the prompt, which saves context, and reappears at the moment of violation.

## Notes

Some rules read like judgment and are invariants in disguise: "every behavior change has a test" can be
approximated by a diff-shape check (a change to the API folder that touches no test). The source names
that rule as its most often violated, because it was filed as discipline only.

A gate is code: the source's first security-hygiene regex shipped unable to match the functions it was
written for, because it had never rejected anything.

Added in review (2026-12-21), not in the source: keeping one line that names the gate, so this agrees
with `meta/enforce-a-rule-that-text-did-not-hold`.
