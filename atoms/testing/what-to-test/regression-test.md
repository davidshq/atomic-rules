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
enforced_by:
  - testing/reintroduce-each-fixed-bug-in-ci
status: draft
---

## Rule

A bug fix comes with a test that fails on the code before the fix and passes after it. Run it both
ways and say that you did; that it should fail is not enough. A bug-fix task starts with the failing
test.

If a fix cannot be tested, say so and say why.

## Why

A regression test that passes on the broken code guards nothing, and it gives confidence that has
not been earned. The only proof that it catches the bug is to see it fail.

## Seen in practice

After a run of regressions, two independent reviews found that every fix of one day could be
reverted with the suite still passing. One existing regression test never changed the file between
its two steps, so the broken code passed it too.

## Further reading

- [Google: what to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html):
  tests belong in the same change, and nobody tests the tests, so a person has to check them.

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
