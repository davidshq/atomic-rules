---
number: 310
id: testing/never-weaken-a-check
title: Never weaken a check to make it pass
kind: rule
summary: When a test, property, scenario or visual comparison fails, fix the code or report the gap; never edit, loosen or mask the check so the new behavior passes.
scope: universal
applies_to: []
tags: [regressions, honesty]
params: {}
requires: []
conflicts: []
related:
  - testing/do-not-weaken-the-product-to-pass-a-test
  - workflow/preserve-behavior
  - testing/prove-a-new-check-can-fail
  - workflow/finish-the-batch-not-a-slice
  - testing/confirm-a-red-first
enforced_by: []
status: draft
---

## Rule

When a check fails after your change, the change is suspect, not the check. Do not:

- rewrite a test or a manual test scenario so that it describes the new behavior;
- delete or skip a test because it fails;
- loosen a property, an assertion or a generator until it passes, without understanding the
  counterexample it printed;
- raise a visual comparison's tolerance, or mask the area that changed, to accept an unexplained
  difference;
- accept new baselines because the fixture they run against is missing or has drifted. That is a
  setup failure: fix the fixture.

If you cannot make the code match the old behavior, leave the work incomplete, say which check still
fails and why, and let the user decide. Changing a check is right only when the user has authorized
the behavior change it records, and then only for the tests that change covers.

That includes raising a timeout, adding a retry or reordering specs to make a red go away. Make the
assertion wait for the right thing instead.

## Why

A check is the record of what the code is meant to do. Edited to match the code, it records whatever
the code now does, and the regression it caught is gone without anyone deciding to accept it.

## Further reading

- [Software Engineering at Google, Unit Testing](https://abseil.io/resources/swe-book/html/ch12.html): when a
  change to the code should change a test, and when not.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/constraint-driven-development/references/floor-guard.md#L10):
  "a test made easier (`.skip`, a deleted test file, an assertion removed from a test that stayed)"
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/loop-design-check/SKILL.md#L126): "no test file deleted/weakened"
- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/antfu-review/SKILL.md#L127): "Never skip or weaken tests, loosen types, or disable lint rules."
- [earendil-works/pi](https://github.com/earendil-works/pi/blob/2792f475002666ecf0cc16ac97d1f8db976778cb/.pi/prompts/deslop.md#L55): "Do not weaken tests to permit simplification."
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-simplify-code/SKILL.md#L68): "Never weaken or remove a test to make a check pass."
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/build-check/SKILL.md#L136):
  "Never weaken, skip, delete or edit a test, a checker config or a package.json"
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/agents/gsd-nyquist-auditor.md#L32):
  "Debugging a failing test by weakening the assertion rather than fixing the implementation"
- [obra/superpowers](../../../research/342894--obra--superpowers--2026-12-23.md): "Fix the code, not the test"
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/docs/build/test-completed-work.md#L45) (part): "reports it without weakening assertions"

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Scope and change control, second bullet's sub-bullet
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/js_tooling.md
  locator: Property-based tests, "Never fix a failing property by loosening it"
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Routine visual regression checks
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/e2e-sweep-discipline.mdc
  locator: third paragraph
  origin: unknown
  backed_by: incident
  date: 2026-08-24
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/rules/test.mdc
  locator: Tests, second bullet
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: 'E2E flaky tests: fix the test over increasing timeouts'
  origin: unknown
  backed_by: stated
```
