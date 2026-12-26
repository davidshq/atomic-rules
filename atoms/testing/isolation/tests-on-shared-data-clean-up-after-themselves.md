---
number: 349
id: testing/tests-on-shared-data-clean-up-after-themselves
title: Tests and checks on shared data clean up after themselves
kind: rule
summary: A test that creates rows in a shared database deletes them in an after-all hook and restores changed rows in an after-each hook; manual batches keep a ledger.
scope: universal
applies_to: []
tags: [e2e, fixtures, databases, cleanup]
params: {}
requires: []
conflicts: []
related:
  - testing/checks-perform-the-key-action
  - testing/concurrent-runs-share-no-writable-state
enforced_by: []
status: draft
---

## Rule

When tests run against a shared database rather than one reset for each run:

- a test that creates a persistent row (a user, a team, a record) deletes it in an after-all hook;
- a test that changes an existing row (its sharing, its ratings) restores it in an after-each hook,
  not in the test's last lines, which a failure skips.

For a manual or agent-driven batch of checks, keep a ledger of the records created for it: which server
or database, their ids and identifying attributes. Reuse those fixtures through the batch. At the end,
remove only what the ledger lists, checking ownership and dependencies first, deleting dependent records
in a safe order, and confirming that unrelated records are untouched. Restore temporary configuration
exactly.

Better still, have a spec create the rows it asserts on (throwaway tasks, tags, projects) rather than
assert on seed rows. Seed users for signing in are fine.

Never change shared seed identity, such as the seed organization's name, that other specs address by
value. A run that stops at the first failure turns one dirty spec into a cascade.

## Why

Each run that leaves a row behind adds another, and nothing resets them. The shared database fills with
leftovers that break later tests and confuse people using it. Cleanup in the test's own last lines runs
only when the test passes, which is when it matters least.

## Seen in practice

The project's end-to-end suite once leaked user accounts into the shared development database on every
run, until the after-all cleanup became a rule.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/.opencode/commands/e2e.md#L62) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Tests, E2E (Playwright), last bullet; Documentation, "State the rule, not the incident" (the leaked-users example)
  origin: unknown
  backed_by: incident
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Playwright E2E, "Clean up anything a spec creates in the shared dev DB"
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/screenshot_review.md
  locator: Completing a screenshot batch
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/e2e-sweep-discipline.mdc
  locator: fourth paragraph
  origin: unknown
  backed_by: stated
  date: 2026-09-14
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/testing/TESTING.md
  locator: Flakiness and maintenance guardrails, first bullet
  origin: unknown
  backed_by: incident
```
