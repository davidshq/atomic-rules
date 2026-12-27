---
number: 327
id: testing/rerun-outside-the-sandbox-before-giving-up
title: Rerun outside the sandbox before saying tests could not run
kind: rule
summary: When a sandbox blocks a test run, request the permission it needs and run it again, before reporting that the tests could not be run.
scope: universal
applies_to: []
tags: [permissions, environment, test-runs]
params: {}
requires: []
conflicts: []
related:
  - testing/environment-failure-is-not-a-product-failure
  - testing/reinstall-locked-dependencies-before-reporting-a-blocker
enforced_by: []
status: draft
---

## Rule

When a test command fails because of the agent's sandbox (a temp folder that cannot be created, a
blocked network, a module or binary that cannot be found though it is installed), run the same
command again and request the permission it needs through the tool's own mechanism. Ask for the
least that will do: network only, if only the network is blocked.

Do not conclude "the tests could not be run" and leave the check to the user without trying this. If
the permission is refused, stop and report the tests as not run.

## Why

A sandbox failure looks like a broken project, but the same command works as the user would run it.
Giving up on the first error hands the user a change that nobody has tested.

## Variants

In Cursor, the source reruns with `required_permissions: ["all"]`, or `["network"]` when only the
network is needed.

## Notes

Added here, not in the source: asking for the least permission, and stopping when it is refused.

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/ai-standards.mdc
  locator: Running Tests
  origin: unknown
  backed_by: stated
```
