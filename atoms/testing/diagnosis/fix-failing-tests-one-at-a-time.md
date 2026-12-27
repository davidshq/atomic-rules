---
number: 286
id: testing/fix-failing-tests-one-at-a-time
title: Fix failing tests one at a time
kind: rule
summary: With several tests failing, fix one, run it, and only then take the next; do not change several tests or fixes in one step.
scope: universal
applies_to: []
tags: [discipline, diagnosis]
params: {}
requires: []
conflicts: []
related:
  - testing/confirm-a-red-before-blaming-the-code
enforced_by: []
status: draft
---

## Rule

When several tests fail, take one, find its cause, fix it and run it before you go on to the next.
After each fix, check whether others went green with it. Do not edit several failing tests in one
pass.

## Why

Failures often share a cause, so the second fix may not be needed. When several changes land
together and the result shifts, nobody can say which change did what.

## In other rule sets

- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-debug/references/fix.md#L5) (part)

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/rules/test.mdc
  locator: Tests, third bullet
  origin: unknown
  backed_by: stated
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .cursor/rules/playwright-e2e.mdc
  locator: Fail fast; When tests fail
  origin: unknown
  backed_by: stated
```
