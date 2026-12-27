---
number: 399
id: tooling/verify-the-bundle-holds-its-settings
title: Verify that the built bundle holds its settings
kind: guard
summary: 'After a frontend build, search the output: the text of the missing-settings error must be absent, and the expected backend host must be present.'
scope: stack
applies_to: [web]
tags: [ci, deployment, silent-failures, configuration]
params:
  expected_host: a string every correct build contains, such as the backend's host name
requires: []
conflicts: []
related:
  - tooling/health-check-after-a-deploy
  - testing/prove-a-new-check-can-fail
enforced_by: []
status: draft
---

## Check

Where a frontend's settings are inlined at build time, CI checks the built files before they are
deployed:

- **negative:** the text of the app's own "missing settings" error does not occur in the bundle.
  With the settings present, the bundler removes that branch as dead code, and the text goes with
  it;
- **positive:** a value that must have been inlined, such as `{{expected_host}}`, does occur.

Either failure stops the deploy, with a message that names the settings to check.

## Why

A build without its settings succeeds. The page it produces throws on load, and every check that
looks only at the exit code or at the presence of files passes. The two searches look at what is
really in the output, and each catches a case the other can miss.

## Seen in practice

The source replaced an earlier build check, which its commit calls ineffective, with this pair.

## Notes

The negative check depends on the bundler removing the dead branch. Confirm once, with a build that
lacks the settings, that the text does appear.

## Further reading

- [Env variables and modes](https://vite.dev/guide/env-and-mode): Vite replaces the settings at build
  time, which lets dead branches be removed.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .github/workflows/ci.yml
  locator: Verify build output step
  origin: unknown
  backed_by: incident
  date: 2026-03-20
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .github/workflows/deploy.yml
  locator: Verify build output step
  origin: unknown
  backed_by: incident
  date: 2026-03-20
```
