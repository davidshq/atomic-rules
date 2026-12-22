---
id: meta/enforce-a-rule-that-text-did-not-hold
title: Enforce by hook a rule that text did not hold
kind: pattern
summary: When a written rule is broken more than once, move it into a mechanical check, and note in the rule that it is enforced and by what.
scope: universal
applies_to: []
tags: [hooks, enforcement]
params: {}
requires: []
conflicts: []
related:
  - meta/guard-messages-say-what-to-do-instead
  - meta/a-guard-has-tests-and-listed-limits
  - meta/gate-invariants-keep-judgment-in-prose
  - git/hook-refuses-writes-in-a-marked-clone
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: tools/hooks/README.md
    locator: 'first paragraph: "It exists because rule text was not followed"'
    origin: unknown
    backed_by: incident
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: AGENTS.md
    locator: human rule 1 and working rule 5, "Enforced by a hook"
    origin: unknown
    backed_by: stated
    date: 2026-10-31
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/agent-rules-ledger.md
    locator: edit-in-the-vm-not-the-host entry, why three layers
    origin: unknown
    backed_by: incident
    date: 2026-09-02
---

## Rule

When the agent has broken a written rule more than once, stop rewording the rule. Add a mechanical
check that refuses the action or asks the user: a pre-tool hook, a permission, a CI step. Then add a
line to the rule: "**Enforced by a hook** (`<path>`, <date>)", with what the hook does. Keep the hook
for rules whose breach is costly and whose trigger a program can recognize; leave judgment to text.

Layers can stack, each covering the last one's hole: a rule targets judgment, a permission deny targets
the tool call, and a git hook targets history. A deny on the edit tools blocks an edit but not a shell
redirect; a commit hook catches what slips through.

## Why

A rule in text depends on the agent recalling it at the right moment, and the moments it matters most
are the ones where attention is elsewhere. A check does not forget. The note in the rule tells the
agent that a refusal it meets is the rule at work, not a fault.

## Seen in practice

A rule in context all session did not stop fifteen edits on the wrong machine, so a deny on the edit tools
and a commit hook were layered under it.

A project's hook was added after the agent staged files against the rule and deleted tracked files
where a rename was asked for.
