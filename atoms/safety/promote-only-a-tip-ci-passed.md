---
number: 241
id: safety/promote-only-a-tip-ci-passed
title: Promote only a commit that CI passed
kind: rule
summary: Push to production only from the exact commit a CI run passed, with no commits since; a green run on an older commit does not count.
scope: universal
applies_to: []
tags: [ci, production, deployment]
params: {}
requires: []
conflicts: []
related:
  - database/classify-each-migration-before-promoting
  - safety/verify-the-backup-on-disk-before-a-production-change
enforced_by:
  - safety/deploy-only-the-commit-ci-passed
status: draft
---

## Rule

- Before a production push, run CI on the exact branch or tag tip you will promote, wait for it to pass,
  and land no further commits before the push.
- A green run on an earlier commit of the branch does not count. Neither does a local run of part of
  the suite, unless CI cannot run at all, and then say so.
- When both schema and application change, promote both from the same commit.

## Why

Where CI runs only on pull requests and the main branch, a long-lived working branch can reach a
production push with no CI result on the commit that will touch production. The rule closes that gap
without making CI run on every branch push.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/github-ops/references/ecc-release-checklist.md#L108)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/production-cloud-promotion.mdc
  locator: Hard gates, CI clause
  origin: unknown
  backed_by: stated
  date: 2026-09-14
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/skills/production-cloud-promotion/SKILL.md
  locator: Phase 3, CI on the promote tip
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: production-cloud-promotion entry, CI on the promote tip
  origin: unknown
  backed_by: stated
```
