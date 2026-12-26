---
number: 353
id: testing/update-every-test-of-changed-behavior
title: Update every test of changed behavior
kind: rule
summary: When behavior changes, search the whole test tree for the old message, flag or value, update every match, and search again to confirm that none is left.
scope: universal
applies_to: []
tags: [behavior-changes, search]
params: {}
requires: []
conflicts: []
related:
  - testing/never-weaken-a-check-to-make-it-pass
  - testing/new-logic-ships-with-its-test
  - testing/keep-a-code-to-test-table
enforced_by: []
status: draft
---

## Rule

When a change alters something tests assert on (a message, a flag, a default, an exit code, a path,
a name):

1. Search the whole test tree, with its helpers and fixtures, for the old form, before editing.
2. Update every match that refers to the old behavior, not only the ones that failed.
3. Search again and confirm that no stale reference is left.

This is part of the same change. A refactoring that changes no observable behavior needs no test
updates; if you are not sure, run the related tests.

## Why

The first failing assertion is rarely the only one. Tests that are skipped, tagged slow or not run
locally keep the old expectation and fail later, for somebody else.

## Notes

This is for a behavior change the user asked for. When a test fails and no behavior change was
intended, `testing/never-weaken-a-check-to-make-it-pass` applies.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/commands/orch-change-feature.md#L30)
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/CONTRIBUTING.md#L251)
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/CONTRIBUTING.md#L731)
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-dev/references/refactor.md#L32) (part)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-work/references/implementation-loop.md#L41) (part)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/96cb393334889490f551333ebbc0257852df712e/.github/PULL_REQUEST_TEMPLATE.md#L13) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/update-related-tests.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/testing.mdc
  locator: '"When code behavior changes, update related tests"'
  origin: unknown
  backed_by: stated
```
