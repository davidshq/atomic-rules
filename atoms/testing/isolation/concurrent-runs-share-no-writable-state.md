---
number: 276
id: testing/concurrent-runs-share-no-writable-state
title: Concurrent test runs share no writable state
kind: rule
summary: Before starting a suite, check for runs already going; never run two against the same database or output folders; wait, or give the second its own.
scope: universal
applies_to: []
tags: [concurrency, databases, test-runs]
params: {}
requires: []
conflicts: []
related:
  - testing/no-heavy-work-beside-a-timed-run
  - tooling/one-isolated-browser-per-agent-session
enforced_by: []
status: draft
---

## Rule

- Before starting a test suite or anything that loads fixtures, check for test processes already
  running in the same environment.
- Never run two suites against the same test database. Wait for the running one, or give the second
  run a disposable database of its own, named explicitly, and remove only that database afterwards.
- For separate concurrent invocations of a browser suite, give each its own artifact and report
  folders, and isolate any writable state such as saved sign-in sessions. Run them one at a time for
  as long as such resources are shared.
- A suite that runs serially because its tests share state stays serial until that sharing is removed.

Two browser-suite runs at once can fail silently: with a fixed port and no server reuse, the second
run's server fails to start and the run reports nothing useful. That includes a foreground run started
beside a background sweep. Do not run a parallel-worker suite against one shared database.

## Why

Two runs on one database load fixtures over each other and delete each other's rows, and the failures
look like flaky tests. Agents, and several agent sessions, start runs without knowing one is already
going.

## Further reading

- [Playwright: parallelism](https://playwright.dev/docs/test-parallel): how one run divides its tests over
  worker processes.

## In other rule sets

- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmod-method/help/multi-engineer-teams.md#L11)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Tests, Rails, second bullet; E2E (Playwright), first bullet
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Playwright E2E, "Tests run serially"
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/e2e-sweep-discipline.mdc
  locator: first paragraph
  origin: unknown
  backed_by: incident
  date: 2026-08-24
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/testing-patterns.mdc
  locator: Agent runs paragraph
  origin: unknown
  backed_by: incident
```
