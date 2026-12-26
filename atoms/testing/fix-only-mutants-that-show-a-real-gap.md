---
number: 287
id: testing/fix-only-mutants-that-show-a-real-gap
title: Fix only the mutants that show a real gap
kind: rule
summary: Add a test for a surviving mutant when it shows wrong behavior no test would catch; leave equivalent mutants and defensive code, and do not chase the score.
scope: universal
applies_to: []
tags: [mutation-testing]
params: {}
requires: []
conflicts: []
related:
  - testing/mutation-testing-runs-incrementally
  - testing/mutation-testing-stays-out-of-ci
  - testing/mutation-score-floor-in-ci
enforced_by: []
status: draft
---

## Rule

For each surviving mutant, ask whether a user or a caller could notice the changed behavior. If so,
write the test that catches it. If the change makes no difference, or sits in defensive code that
cannot be reached, leave it or disable it with a reason. Stop when what remains is of the second
kind.

## Why

The last few percent are mostly mutants that change nothing. Tests written for them tie the suite to
the implementation and find no bugs.

## Further reading

- [Stryker: equivalent mutants](https://stryker-mutator.io/docs/mutation-testing-elements/equivalent-mutants/): mutants
  that no test can kill, and why a score below 100% is fine.
- [Google: State of Mutation Testing](https://research.google/pubs/state-of-mutation-testing-at-google/): showing
  people only the mutants worth their time.

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/TESTING.md
  locator: Pragmatic Approach; Disabling Mutants
  origin: unknown
  backed_by: stated
```
