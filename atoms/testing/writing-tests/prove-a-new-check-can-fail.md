---
number: 319
id: testing/prove-a-new-check-can-fail
title: Prove a new check can fail
kind: rule
summary: After writing a property, a visual comparison or another check, temporarily break the code it guards and confirm it fails, then restore the code.
scope: universal
applies_to: []
tags: [mutation, verification]
params: {}
requires: []
conflicts: []
related:
  - testing/never-weaken-a-check
  - testing/property-based-tests
  - testing/incremental-mutation-testing
  - safety/never-discard-changes-you-did-not-make
enforced_by: []
status: draft
---

## Rule

A check that has never failed has not been shown to check anything. Before finishing a new property,
assertion suite or visual comparison:

- temporarily break the code it guards (flip a condition, change a constant, add a visible CSS
  regression) and confirm the check fails;
- restore the code, rebuild if needed, and confirm it passes again. Restore it from a copy that you made
  before you broke it, or undo that one edit, never with `git checkout` or `git restore`: they also remove
  the file's other changes that are not staged;
- for a suite that compares against baselines, also run it twice unchanged to confirm it is stable.

After upgrading a test runner or a mutation-testing tool, confirm that it still detects a known
failure, not merely that a dry run passes.

## Why

A check can pass for the wrong reason: it asserts "one of the errors" instead of "the first error", its
selector matches nothing, its tolerance swallows the change. Breaking the code once is the cheapest way
to find out.

## Notes

Added in review (2026-12-27), not in the sources: how to restore the code.

## Further reading

- [Google: Mutation Testing](https://testing.googleblog.com/2021/04/mutation-testing.html): the same idea done
  by a tool: break the code and see whether a test fails.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-review-and-quality/SKILL.md#L164): "Invert one condition the change adds"
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/code-modernization/commands/modernize-transform.md#L81):
  "Temporarily break the new code in one small way that matters"
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-work/references/implementation-loop.md#L34):
  "confirm after implementing that the test fails when each guard alone is removed"
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/writing-good-tests.md#L168): "A mutation nothing catches marks the behavior as unprotected"
- [simonwillison/agentic-engineering-patterns](../../../research/simonwillison--agentic-engineering-patterns--2026-12-23.md): "See a new test fail"
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/diagnosing-bugs/SKILL.md#L125) (part): "Watch it fail."
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/mutation-testing/SKILL.md#L20) (part): "checks whether tests fail"

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Tests, JavaScript, "Property-based tests"
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/js_tooling.md
  locator: Property-based tests, "Prove the property can fail"; StrykerJS, upgrade bullets
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Routine visual regression checks, last paragraph
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: docs/test-strategy.md
  locator: Lessons from the defects, "A test of the watcher must be able to fail without it"
  origin: unknown
  backed_by: incident
- repo: davidshq/ruledex-store
  commit: 0b354060d794
  path: hooks/README.md
  locator: Verifying it works
  origin: unknown
  backed_by: stated
```
