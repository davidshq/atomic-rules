---
id: testing/wait-on-state-and-freeze-the-clock
title: Wait on state, and freeze the clock
kind: rule
summary: Tests wait for the state they need, never a fixed sleep, and freeze the clock for any assertion that crosses a date boundary such as today or this week.
scope: universal
applies_to: []
tags: [flaky-tests, time, async]
params: {}
requires: []
conflicts: []
related:
  - testing/confirm-a-red-before-blaming-the-code
  - testing/never-weaken-a-check-to-make-it-pass
enforced_by: []
status: draft
---

## Rule

- Wait for the state an assertion needs (`waitFor`, `findBy...`, polling assertions), never a fixed sleep.
  Debounced saves and toasts that clear themselves are the usual traps.
- In browser tests, use assertions that retry (`await expect(el).toBeVisible()`), not a single look
  (`expect(await el.isVisible()).toBe(true)`).
- When the app restores a setting from the server after first paint, wait until it has settled before
  acting on it, or a click mid-restore is undone.
- Freeze the clock for any assertion that depends on "now": today, due today, this week.

## Why

A fixed sleep is too short on a slow run and wasted time on a fast one, and a test that reads the real
clock fails on the one day its boundary moves. Both look like product bugs when they fail.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/testing/TESTING.md
  locator: Flakiness and maintenance guardrails
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: 'E2E: Prefer event-based waits over fixed timeouts'
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/testing-standards.mdc
  locator: Testing Library; Playwright (E2E)
  origin: unknown
  backed_by: stated
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .cursor/rules/playwright-e2e.mdc
  locator: Speed
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: docs/test-strategy.md
  locator: Waiting in integration tests, first bullet
  origin: unknown
  backed_by: stated
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: TESTING.md
  locator: Functional tests, Guidelines, third bullet
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/dev/TESTING.md
  locator: E2E stability and consistency
  origin: unknown
  backed_by: stated
```
