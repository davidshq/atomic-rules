---
number: 288
id: testing/focused-tests-fail-lint
title: Focused tests fail lint
kind: guard
summary: Lint fails on a test focus marker left in the code (such as `.only` or `fit`), so a debugging run cannot silently shrink the suite to a few tests.
scope: universal
applies_to: []
tags: [lint, ci]
params:
  focus_markers: the framework's markers that run only some tests, such as `it.only` or `fdescribe`
requires: []
conflicts: []
related:
  - testing/never-weaken-a-check-to-make-it-pass
enforced_by: []
status: draft
---

## Check

The lint configuration for test files reports {{focus_markers}} as an error, not a warning. The commit
hook and CI both run it.

## Why

Focusing a test is a normal step while debugging, by a person or an agent. Left in, it makes the
runner skip everything else and still report success, so the suite looks green while running a
fraction of itself. Lint is the cheapest place to catch it, before the commit.

## Further reading

- [Vitest: allowOnly](https://vitest.dev/config/allowonly): Vitest itself refuses focused tests in CI by default.
- [Playwright: forbidOnly](https://playwright.dev/docs/api/class-testconfig): the same, but it must be turned
  on.

## In other rule sets

- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/cross-browser-testing/references/rule.md#L16) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: eslint.config.mjs
  locator: test/javascript block, `vitest/no-focused-tests`
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/js_tooling.md
  locator: Formatting conventions, "Spec rule sets"
  origin: unknown
  backed_by: stated
```
