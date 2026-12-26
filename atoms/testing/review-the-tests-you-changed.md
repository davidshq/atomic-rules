---
number: 329
id: testing/review-the-tests-you-changed
title: Review the tests you changed
kind: procedure
summary: After changing tests, mocks or fixtures, check them against the testing guide, look for slow ones, and rerun everything that uses them.
scope: universal
applies_to: []
tags: [mocks, fixtures]
params:
  testing_guide: the project's guide to writing tests
requires: []
conflicts: []
related:
  - review/review-the-sessions-own-changes
  - testing/cover-a-change-with-the-right-tests
  - testing/mocks-match-the-real-shape
  - testing/never-weaken-a-check-to-make-it-pass
  - testing/mark-slow-tests-and-leave-them-out-of-quick-runs
enforced_by: []
status: draft
---

## Steps

After you add or change a test, a mock, a fixture or a test helper:

1. Compare it with {{testing_guide}}, and document it the way the guide asks.
2. Check that each test can fail for the reason in its name, and that no assertion was loosened to
   get a pass.
3. Look at how long the tests take. If one is much slower than its neighbors, find out why: a real
   wait, a real network call, setup that could be shared.
4. Rerun the changed tests, and every other test that uses the changed mock, fixture or helper.
   Search for its uses; do not guess.
5. Report what was rerun and the result.

## Why

A shared fixture is used by tests nobody had in mind when it was changed. A change that makes one
test pass can break others, or make them pass without checking anything.

## Notes

Added here, not in the sources: step 2, and finding the users of a helper by a search.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/review-tests.md
  locator: whole command
  origin: user
  backed_by: stated
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .cursor/commands/review-for-tests.md
  locator: whole command
  origin: user
  backed_by: stated
```
