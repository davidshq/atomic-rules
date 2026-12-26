---
number: 484
id: workflow/preserve-behavior-unless-authorized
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
  - testing/never-weaken-a-check-to-make-it-pass
  - workflow/fix-forward-ask-before-rollback
  - workflow/ask-before-structural-churn
  - workflow/dont-unify-deliberate-differences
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
