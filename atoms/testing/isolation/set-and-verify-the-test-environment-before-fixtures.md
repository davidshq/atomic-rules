---
number: 334
id: testing/set-and-verify-the-test-environment-before-fixtures
title: Set and verify the test environment before loading fixtures
kind: rule
summary: A one-off script that loads test fixtures sets the test environment explicitly and checks it took effect, because the shell may default to development.
scope: universal
applies_to: []
tags: [fixtures, databases, environment]
params:
  env_var: the variable that selects the environment
requires: []
conflicts: []
related:
  - testing/concurrent-runs-share-no-writable-state
enforced_by: []
status: draft
---

## Rule

A scratch check or script that loads the test helper or fixtures sets `{{env_var}}=test` explicitly in
its own command, and verifies that it is in the test environment before anything is loaded. Do not
rely on the shell or container's default.

## Why

Loading fixtures replaces table contents. Dev containers usually default to the development
environment, so a script that forgets to switch wipes the development database the user is working in.

## Variants

The source uses Rails with `RAILS_ENV=test`, run inside a server container that inherits
`RAILS_ENV=development`.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Tests, Rails, third bullet
  origin: unknown
  backed_by: stated
```
