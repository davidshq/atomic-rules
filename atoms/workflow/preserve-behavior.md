---
number: 484
id: workflow/preserve-behavior
title: Preserve behavior unless the user authorizes a change
kind: rule
summary: A refactor, migration or cleanup keeps what users see and what is stored exactly as it was; improvements and old bug fixes need the user's specific yes.
scope: universal
applies_to: []
tags: [refactoring, scope, behavior]
params: {}
requires: []
conflicts: []
related:
  - testing/never-weaken-a-check
  - workflow/fix-forward-ask-before-rollback
  - workflow/ask-before-structural-churn
  - workflow/keep-deliberate-differences
enforced_by: []
status: draft
---

## Rule

Keep existing behavior unless the user has specifically authorized changing it. An instruction to
refactor, migrate, simplify or clean up does not authorize behavioral improvements, and it does not
authorize fixing bugs that were already there. Note such a bug and ask; do not fix it on the way past.

Before replacing an implementation, find out what it actually does and check it: what it lets the
user edit and what it shares, what it saves, when it refreshes, what it validates, how it fails and
where it navigates. The replacement must match each of these.

Swapping a helper for a "nearly equivalent" one counts as a behavior change when the new one accepts
more inputs or falls back differently. Treat such a swap as intended, with a focused test, never as a
mechanical substitution.

A proposal or plan says plainly which existing behavior changes and which stays the same.

## Why

A rewrite that also "improves" things cannot be checked against the old version, because every
difference might be on purpose. Users depend on behavior nobody wrote down, including some of the
bugs. Holding behavior fixed makes the refactor reviewable, and leaves each real change to be decided
on its own.

## Seen in practice

During a framework migration, error handling written as `error.message || fallback` was replaced with
shared error helpers. One helper accepted more shapes of rejection, and another changed the message
shown when an HTTP failure had no body. The project's guide now says to treat these swaps as changes
in behavior, with tests.

## Further reading

- [Definition of Refactoring](https://martinfowler.com/bliki/DefinitionOfRefactoring.html): changes the
  structure without changing observable behavior.
- [Hyrum's Law](https://www.hyrumslaw.com/): with enough users, somebody depends on every observable
  behavior.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/commands/orch-refine-code.md#L2): "restructure without changing behavior"
- [earendil-works/pi](https://github.com/earendil-works/pi/blob/2792f475002666ecf0cc16ac97d1f8db976778cb/.pi/prompts/deslop.md#L52): "Preserve intended behavior unless the user explicitly approves a change."
- [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/skills/safe-refactor/SKILL.md#L12):
  "Preserve public interfaces, failure behavior, ordering, and compatibility unless explicitly scoped."
- [pbakaus/impeccable](../../research/130167--pbakaus--impeccable--2026-12-23.md): "Refining keeps behavior; only a redesign replaces it"
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/docs/agents/amelia-dev.md#L35) (part): "refactors in small behavior-preserving steps"
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/design/catalogs.md#L371) (part), in a design for remote catalogs:
  "Refactoring into the shared layer must be incremental and behavior-preserving"

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Scope and change control, first two bullets
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Error-message policies
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: openspec/config.yaml
  locator: rules.proposal, first rule
  origin: unknown
  backed_by: stated
- repo: o19s/splainer-search
  commit: 5a5abc63cdbf
  path: .cursor/rules/GENERAL.md
  locator: last bullet
  origin: user
  backed_by: stated
```
