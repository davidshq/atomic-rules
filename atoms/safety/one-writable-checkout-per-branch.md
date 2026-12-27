---
number: 239
id: safety/one-writable-checkout-per-branch
title: One writable checkout per branch
kind: rule
summary: When a repo is cloned on two machines, edit and commit in one; the other only reports findings, so two writers cannot silently diverge.
scope: universal
applies_to: []
tags: [git, vm, concurrency]
params: {}
requires: []
conflicts: []
related:
  - git/hook-refuses-writes-in-a-marked-clone
  - safety/never-discard-changes-you-did-not-make
  - meta/enforce-a-rule-that-text-did-not-hold
enforced_by:
  - git/hook-refuses-writes-in-a-marked-clone
status: draft
---

## Rule

- Where the same repo is checked out in two places with no shared folder (a sandbox VM and the host,
  say), choose one as the only writable tree. All edits and commits happen there.
- A session in the other checkout reports its findings in chat and lets the writable side make the
  change. Do not edit the same path in both places.
- To move work across, move the finding, not the file. Copy only what cannot be regenerated, and
  regenerate derived files on the writable side.

## Why

Both trees look correct on their own, and `git status` on either shows nothing wrong, so divergence is
invisible while it happens.

## Seen in practice

One review session on the second checkout ended with nine diverged files, a rule that existed in two
drafts, and a database migration whose file sat on one machine while its applied-version row sat in the
other machine's database. Reconciling cost more than the work.

## Notes

A second checkout can still be worth keeping, for example to keep some credentials out of the agent's
sandbox.

## In other rule sets

- [unclebob/swarm-forge](../../research/4134--unclebob--swarm-forge--2026-12-23.md)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/edit-in-the-vm-not-the-host.mdc
  locator: whole rule
  origin: unknown
  backed_by: incident
  date: 2026-09-02
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: edit-in-the-vm-not-the-host entry
  origin: unknown
  backed_by: incident
```
