---
number: 324
id: testing/regression-test
title: 'Regression test: a fix lands with a test that fails without it'
kind: rule
summary: Every bug fix comes with a test that was run against the code before the fix and failed there; a test that passes on broken code does not count.
scope: universal
applies_to: []
tags: [bug-fixes, regressions]
params: {}
requires: []
conflicts: []
related:
  - testing/prove-a-new-check-can-fail
  - testing/new-logic-ships-with-its-test
  - review/verify-findings
enforced_by:
  - testing/reintroduce-each-fixed-bug-in-ci
status: draft
---

## Rule

A bug fix comes with a test that fails on the code before the fix and passes after it. Run it both
ways and say that you did; that it should fail is not enough. A bug-fix task starts with the failing
test.

If you have shown that the bug is real but an automated test of the fix is not practical, fix it, say why
there is no test, and show other evidence from before and after the fix, such as a command's output or a
screenshot.

## Why

A regression test that passes on the broken code guards nothing, and it gives confidence that has
not been earned. The only proof that it catches the bug is to see it fail.

## Seen in practice

After a run of regressions, two independent reviews found that every fix of one day could be
reverted with the suite still passing. One existing regression test never changed the file between
its two steps, so the broken code passed it too.

## Notes

Added in review (2026-12-26), not in the source: the bug must be shown to be real, and other evidence
takes the place of the missing test.

## Further reading

- [Google: what to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html):
  tests belong in the same change, and nobody tests the tests, so a person has to check them.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/debugging-and-error-recovery/SKILL.md#L299): "A regression test exists that fails without the fix"
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/COMMANDS-QUICK-REF.md#L79): "reproduce it as a failing regression test, fix to green"
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-po/assets/bug-template.md#L39):
  "new regression tests shall fail without the fix and pass across affected cases."
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-dogfood/references/phases.md#L142):
  "Add an automated regression test that fails before the fix and passes after"
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/design-review/sections/test-bootstrap.md#L192): "When fixing a bug, write a regression test that fails before the fix"
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/CONTRIBUTING.md#L249): "Bug fixes also need a regression test that fails before the fix and passes"
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/CONTRIBUTING.md#L739):
  "Confirm regression tests exist for bug fixes and that they would fail without the fix"
- [KentBeck/BPlusTree3](../../../research/415--KentBeck--BPlusTree3--2026-12-23.md): "A defect gets a test that fails without the fix"
- [mattpocock/skills](../../../research/356190--mattpocock--skills--2026-12-23.md): "Regression test written before the fix, watched failing"
- [multica-ai/andrej-karpathy-skills](../../../research/242874--multica-ai--andrej-karpathy-skills--2026-12-23.md): "Turn 'fix the bug' into a failing test"
- [Nutlope/hallmark](https://github.com/Nutlope/hallmark/blob/04977e15f3dfd6ee4b74c887dac3eb52665d6c92/CONTRIBUTING.md#L60): "Add a test that fails on `main` and passes with your fix."
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md#L319): "Bug found? Write failing test reproducing it."

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Verification, "A fix lands with a test that fails on the code before it"
  origin: unknown
  backed_by: incident
  date: 2026-09-23
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: docs/test-strategy.md
  locator: The diagnosis; The rules, rule 1
  origin: unknown
  backed_by: incident
  date: 2026-09-20
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: openspec/config.yaml
  locator: rules.tasks, first item
  origin: unknown
  backed_by: stated
```
