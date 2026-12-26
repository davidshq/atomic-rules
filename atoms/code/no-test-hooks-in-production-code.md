---
number: 60
id: code/no-test-hooks-in-production-code
title: No test-only hooks in production code
kind: rule
summary: Production modules import their dependencies directly; tests replace them with module mocks or stubbed globals kept in the spec, not injection points.
scope: stack
applies_to: [javascript, typescript, python, ruby]
tags: [testing, mocking, design]
params: {}
requires: []
conflicts: []
related:
  - code/written-to-be-read-once
enforced_by: []
status: draft
---

## Rule

- Do not add parameters, setters or registries to a production module only so a test can swap a
  dependency (an "injected transport", a `setClientForTesting`).
- Modules import what they use. Tests substitute at the module boundary with the test runner's tools:
  mock the imported module, or stub the global it calls.
- Keep each fake in the spec that uses it. Do not ship shared fakes inside production modules.

## Why

A seam added only for tests is code that production never uses differently, and readers must still
learn it. It also tempts a test to inject a fake that drifts from the real dependency. Where the test
runner can replace a module, it can test the code as it is written.

## Notes

This fits languages whose test runners can replace modules or globals, as JavaScript's can. Where
replacing a module is not possible, passing dependencies in is the normal design, and this atom does
not apply.

Added in review (2026-12-21), not in the source: TypeScript, Python and Ruby in `applies_to`; the source
is JavaScript.

## Further reading

- [Mocking modules](https://vitest.dev/guide/mocking/modules): how one test runner replaces a module
  without a change to the code under test.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Stimulus HTTP conventions, "No injected transports"
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/js_tooling.md
  locator: Controller test fixtures, last paragraph
  origin: unknown
  backed_by: stated
```
