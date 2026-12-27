---
number: 344
id: testing/test-isolation
title: 'Test isolation: each test sets up and cleans up its own state'
kind: rule
summary: A test covers one feature, passes alone and in any order, and prepares and cleans up its own environment in the setup and teardown hooks.
scope: universal
applies_to: []
tags: [isolation, readability]
params: {}
requires: []
conflicts: []
related:
  - testing/reset-module-singletons-between-tests
enforced_by: []
status: draft
---

## Rule

- Test one feature in each test.
- No test needs another to have run before it.
- Prepare what the test needs in the setup hook, and remove everything it left behind in the teardown
  hook, which runs after a failure too. Do not clean up in the test's own last line.
- For data that outlives the run, such as rows, files or accounts, the setup does not trust the last
  teardown: it removes leftovers first, or uses names that are new in each run. A run that was killed
  never reached its teardown.
- The teardown also covers anything the whole process shares: `PATH`, another environment variable, the
  current folder, the clock, the locale. Save the original in the setup and restore it in the teardown.

## Why

A test that depends on another passes or fails with the order and the selection of the run. It cannot
be run alone to find a fault, and one failure turns into many. A failed assertion ends the test before
its last line, so a change that is undone there leaks into every later test.

## Notes

Merged in review (2026-12-23): `testing/restore-global-state-even-when-a-test-fails` was folded into this
atom.

Added in review (2026-12-23), not in the source: the setup that does not trust the teardown.

## Further reading

- [Playwright: isolation](https://playwright.dev/docs/browser-contexts): why each test starts from a clean
  state.
- [Cypress: best practices](https://docs.cypress.io/app/core-concepts/best-practices): tests that run
  independently, and an opposing view on teardown: clean up before a test, not after.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/test-driven-development/SKILL.md#L311)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/.opencode/commands/e2e.md#L62)
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/powershell.md#L80)
- [mcollina/skills](https://github.com/mcollina/skills/blob/80b0da77af6efaed18e8741d9905cac5b95ead08/skills/node/rules/testing.md#L145)

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: TESTING.md
  locator: Functional tests, Guidelines, second bullet
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: Summary, item 44
  origin: unknown
  backed_by: incident
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/testing/TEST_PATTERNS.md
  locator: 5. Test Setup and Teardown
  origin: unknown
  backed_by: stated
```
