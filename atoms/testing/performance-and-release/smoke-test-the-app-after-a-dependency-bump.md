---
number: 338
id: testing/smoke-test-the-app-after-a-dependency-bump
title: Smoke-test the running app after a dependency bump
kind: rule
summary: After updating dependencies, start the app, sign in, watch the browser console for new errors and exercise what the bump touches, before committing.
scope: stack
applies_to: [web]
tags: [dependencies, browser, verification]
params: {}
requires: []
conflicts: []
related:
  - testing/prove-ui-changes-with-screenshots
  - tooling/one-runtime-version-everywhere
  - testing/reinstall-locked-dependencies-before-reporting-a-blocker
enforced_by: []
status: draft
---

## Rule

After bumping dependencies, and before committing:

1. Rebuild and start the app the usual way.
2. Sign in, and keep the browser console open.
3. Look for new errors or warnings in the console.
4. Use the screens and features the updated packages serve: a charting library's charts, an editor
   package's editor.

## Why

A green test suite after an upgrade proves less than it seems to. Unit tests usually stub the very
packages that changed, and frontend packages often fail only at runtime in a real browser: a renamed
export loaded by an import map, a stylesheet that moved. A few minutes in the running app catch what
the suite cannot see.

## In other rule sets

- [antfu/skills](../../../research/6173--antfu--skills--2026-12-23.md)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: How to update Quepid's dependencies, step 5
  origin: unknown
  backed_by: stated
```
