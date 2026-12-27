---
number: 306
id: testing/mutation-score-floor-in-ci
title: A mutation-score floor in CI
kind: guard
summary: A CI job runs full mutation testing on a schedule or trigger and fails when the score drops below a threshold that is raised as the score improves.
scope: universal
applies_to: []
tags: [mutation-testing, ci]
params: {}
requires: []
conflicts:
  - testing/mutation-testing-stays-out-of-ci
related:
  - testing/mutation-testing-runs-incrementally
  - testing/new-logic-ships-with-its-test
  - testing/unit-tests-run-with-the-network-off
enforced_by: []
status: draft
---

## Check

A CI workflow runs a full, non-incremental mutation-testing pass over the default scope, on manual
trigger or a schedule, and fails when the overall mutation score is below the configured `break`
threshold. Set the threshold a little under the current score, so it catches a real drop in how well the
tests assert without failing on run-to-run noise, and raise it as the score improves. Local runs over a
few files are not held to it.

## Why

Coverage only proves a line ran. A falling mutation score shows tests that no longer catch changes to
the code, and a floor stops that from happening quietly.

## Further reading

- [Stryker: thresholds](https://stryker-mutator.io/docs/stryker-js/configuration/): the `break` value, which is off by
  default.
- [Software Engineering at Google, Testing Overview](https://abseil.io/resources/swe-book/html/ch11.html): why
  coverage says little about what the tests check.

## In other rule sets

- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/mutation-testing/SKILL.md#L21) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/js_tooling.md
  locator: StrykerJS mutation testing, nightly workflow bullet
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: test/mutation/nightly.config.mjs
  locator: header comment and thresholds
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .github/workflows/mutation.yml
  locator: whole file
  origin: unknown
  backed_by: stated
```
