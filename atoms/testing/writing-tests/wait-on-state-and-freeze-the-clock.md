---
number: 354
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
  - testing/confirm-a-red-first
  - testing/never-weaken-a-check
  - testing/api-setup-for-browser-tests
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
- Freeze the clock for any assertion that depends on "now": today, due today, this week. Freeze
  only the date, and leave the timers running: `vi.useFakeTimers({ toFake: ["Date"] })` in Vitest,
  `page.clock.setFixedTime()` in Playwright. With the timers stopped as well, `waitFor` may never look
  again.

## Why

A fixed sleep is too short on a slow run and wasted time on a fast one, and a test that reads the real
clock fails on the one day its boundary moves. Both look like product bugs when they fail.

## Notes

Added in review (2026-12-23), not in the source: freezing only the date. Tested with Vitest and Testing
Library: with all timers faked, `waitFor` was still waiting after 3 seconds.

## Further reading

- [Playwright: assertions](https://playwright.dev/docs/test-assertions): which assertions retry, and why to
  prefer them.
- [Playwright: clock](https://playwright.dev/docs/clock): `setFixedTime` is the recommended way to fix the time.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/e2e-runner.md#L107): "Wait for conditions, not time"
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/docs/build/test-completed-work.md#L41): "waiting on conditions rather than sleeps"
- [earendil-works/pi](../../../research/128952--earendil-works--pi--2026-12-23.md): "Wait for the effect, not for seconds"
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/docs/pregate.md#L2520): "a fixed sleep, not a polling loop"
- [mcollina/skills](../../../research/2005--mcollina--skills--2026-12-23.md): "Wait on a condition, not on time"
- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/vitest/references/advanced-vi.md#L285) (part): "`vi.waitFor` retries until assertion passes"
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/condition-based-waiting.md#L53) (part): "Wait for state"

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
