---
number: 300
id: testing/mark-slow-tests-and-leave-them-out-of-quick-runs
title: Mark slow tests and leave them out of quick runs
kind: rule
summary: Mark each slow test with the runner's own marker and leave marked tests out of the default run; look for the cause of the slowness before marking.
scope: universal
applies_to: []
tags: [speed, feedback]
params: {}
requires: []
conflicts: []
related:
  - testing/three-tiers-of-checks
  - testing/every-test-run-has-a-timeout
enforced_by: []
status: draft
---

## Rule

Mark a slow test with the test runner's own marker or tag, and leave marked tests out of the default
run. Set the time above which a test counts as slow. When a test turns out to be slower than that,
first find out why: a real sleep, a missing mock, a scope that is too wide. Mark it only if it
cannot reasonably be made faster.

Keep a separate command that runs every test, the slow ones included.

## Why

A default run that is quick gets run often. Without a mark, each slow test makes every run longer for
everybody, and nobody can tell which tests are slow on purpose.

## Variants

One source counts a test as slow above 5 seconds, and has a script that times the suite and tags the
slow tests. Another uses pytest markers: `unit`, `integration`, `e2e`, `slow` and `load`.

## Further reading

- [pytest: basic patterns](https://docs.pytest.org/en/stable/example/simple.html): a `slow` marker and a
  `--runslow` option.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/python-testing/SKILL.md#L657) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/testing.mdc
  locator: '"Per-test duration limit", items 1 to 4'
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/testing/BATS_GUIDE.md
  locator: Slow Test Tagging; Running Tests
  origin: unknown
  backed_by: stated
- repo: davidshq/dev-principles
  commit: 59987ac99317
  path: python/development-environment.md
  locator: pytest markers
  origin: user
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/testing/TEST_STRATEGY.md
  locator: Test Execution Best Practices
  origin: unknown
  backed_by: stated
```
