---
number: 515
id: workflow/let-tools-check-what-tools-can
title: Let a tool check what a tool can check
kind: rule
summary: When a linter, formatter, test or script can settle a question reliably and cheaply, run it instead of judging by reading; a default, not an absolute rule.
scope: universal
applies_to: []
tags: [tools, verification, lint, scripts]
params: {}
requires: []
conflicts: []
related:
  - meta/enforce-a-rule-that-text-did-not-hold
  - workflow/check-existing-tools-first
  - workflow/no-unrequested-hardening
  - tooling/conventions-as-lint-rules
  - testing/fix-only-mutants-that-show-a-real-gap
enforced_by: []
status: draft
---

## Rule

When a deterministic tool can settle a question at a reasonable cost, run the tool and act on its output.
Do not work the answer out by reading. For example:

- style and layout: the formatter and the linter;
- types and unused code: the type checker or the compiler;
- whether behavior still holds: the tests;
- whether the tests would catch a mistake: mutation testing;
- counts, lists and comparisons over many files: a search command or a short script.

Spend your own judgment on what the tool cannot decide: what the user wants, whether a design is sound,
and what a finding means.

When you keep making the same check by hand and no tool covers it, suggest one to the user.

This is a default, not an absolute rule. Check it yourself when that costs less overall than building and
maintaining the automated check. For example, driving the browser once to confirm a change can be better
than writing an end-to-end test for something that is unlikely to break again.

## Why

A tool gives the same answer every time, covers every file, and costs little to run again. An agent that
judges by reading can miss a case, can answer differently the next time, and spends time and tokens on
every repeat. An automated check also has a cost, to write and to maintain, so it pays off only when the
question comes up often enough or a miss is costly.

## Notes

`meta/enforce-a-rule-that-text-did-not-hold` is about the rules: which become a check and which stay text.
This atom is about the work: what the agent uses to answer a question.

Written at the library owner's request, not extracted from a repo. The wording is the agent's.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/rules-distill/SKILL.md#L264) (part):
  "Scripts guarantee exhaustiveness; the LLM guarantees contextual understanding."
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmod-method/doc-templates/template-agent-readiness.md#L94) (part): "that can be promoted into deterministic linters"
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-code-review/references/personas/project-standards-reviewer.md#L54) (part): "Focus on semantic compliance that tools miss."

## Sources

```yaml
- repo: local
  commit: none
  path: session
  locator: request for an atom on using deterministic checks over agent judgment
  origin: user
  backed_by: stated
  date: 2026-12-26
```
