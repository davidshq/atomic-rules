---
number: 232
id: safety/live-tests-use-only-the-test-account
title: Live tests write only to the test account
kind: rule
summary: Every script or test that writes to a real service runs as a dedicated test account, and checks the account it is signed in to before its first write.
scope: universal
applies_to: []
tags: [live-services, test-data]
params:
  account_check: the function or script that stops unless the test account is signed in
requires: []
conflicts: []
related:
  - safety/check-other-sessions-before-resetting-shared-state
  - safety/verify-the-backup-on-disk-before-a-production-change
enforced_by: []
status: draft
---

## Rule

Anything that calls the real service (integration tests, smoke tests, experiments, one-off scripts)
uses the dedicated test account. Never write to the user's own account. Read from it only for the
purposes the user has named.

- Each script asks the service which account it is signed in to, and stops unless it is the test
  account, before its first write. Use the project's shared check: `{{account_check}}`.
- The credentials and the account's id stay in files that git ignores.

## Why

A script picks up whichever credentials it finds. Relying on the right token being in place protects
the user's data only until the first mix-up, and a sync or delete script can do its damage in
seconds.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/verification-loop/SKILL.md#L39) (part)

## Sources

```yaml
- repo: davidshq/bookmarks-raindrop-sync
  commit: 620a3829816c
  path: AGENTS.md
  locator: Live Raindrop tests use the test account only
  origin: unknown
  backed_by: stated
- repo: davidshq/bookmarks-raindrop-sync
  commit: 620a3829816c
  path: scripts/lib/token.mjs
  locator: assertTestAccount
  origin: unknown
  backed_by: stated
```
