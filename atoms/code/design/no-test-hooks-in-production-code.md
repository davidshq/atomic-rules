---
number: 60
id: code/no-test-hooks-in-production-code
title: No test-only hooks in production code
kind: rule
summary: Where the test runner can replace modules, production code imports its dependencies directly; tests use module mocks or stubbed globals, not injection.
scope: stack
applies_to: [javascript, typescript, python, ruby]
tags: [testing, mocking, design]
params: {}
requires: []
conflicts: []
related:
  - code/kiss
  - testing/reset-module-singletons-between-tests
enforced_by: []
status: draft
---

## Rule

When the test runner can replace a module or a global, as JavaScript's can, keep test-only hooks out of
production code. Where it cannot, pass dependencies in; that is the normal design there.

- Do not add parameters, setters or registries to a production module only so a test can swap a
  dependency (an "injected transport", a `setClientForTesting`). The one exception is a helper that resets
  a connection, client, store or cache kept at module level.
- Modules import what they use. Tests substitute at the module boundary with the test runner's tools:
  mock the imported module, or stub the global it calls.
- Keep fakes out of production modules: in the spec that uses them, or in a test helper or setup file when
  several specs share one. The one exception is a recording version of a device that a test machine
  does not have, such as a screen, a sound card or a printer.

## Why

A seam added only for tests is code that production never uses differently, and readers must still
learn it. It also tempts a test to inject a fake that drifts from the real dependency. Where the test
runner can replace a module, it can test the code as it is written.

## Notes

Added in review (2026-12-21), not in the source: TypeScript, Python and Ruby in `applies_to`; the source
is JavaScript.

Corrected in review (2026-12-26): the source keeps each fake in the spec that uses it; shared test
helpers are now allowed. Added in the same review, not in the source: the reset helper, and the
recording version of a device.

Corrected in review (2026-12-27): the limit to test runners that can replace modules moved from these notes to
the rule.

## Further reading

- [Mocking modules](https://vitest.dev/guide/mocking/modules): how one test runner replaces a module
  without a change to the code under test.

## In other rule sets

- [anthropics/claude-plugins-official](../../../research/50509--anthropics--claude-plugins-official--2026-12-23.md)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-code-review/references/personas/testing-reviewer.md#L12)
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md#L219)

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
