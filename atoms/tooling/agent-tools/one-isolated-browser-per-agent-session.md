---
number: 374
id: tooling/one-isolated-browser-per-agent-session
title: One isolated browser per agent session
kind: rule
summary: Launch the browser-automation server with an isolated profile per session, close the browser when done, and never touch another session's browser.
scope: stack
applies_to: [playwright-mcp]
tags: [browser, concurrency, mcp]
params: {}
requires: []
conflicts: []
related:
  - testing/concurrent-runs-share-no-writable-state
  - safety/check-other-sessions-before-resetting-shared-state
enforced_by: []
status: draft
---

## Rule

- Run the Playwright MCP server with `--isolated`, so each session gets its own temporary browser
  profile. Rules in the repo do not configure the MCP server; check that the active client's launch
  arguments include it.
- Within one session, batches that drive the same browser run one after another, so they do not take
  over each other's navigation.
- When a browser task finishes or stops at a blocker, close the browser (`browser_close`) before
  handing back. Keep it open while the work continues across turns.
- Never close or stop another session's browser without the user's permission. If a shared profile is
  locked by one, ask before stopping it, stop only that one, and if the user says no, record the
  blocker. Do not skip a required browser check because the browser is busy.

## Why

Without isolation every session shares one persistent profile, the browser locks it, and a second
session fails with "Browser is already in use". Closing your own browser releases it for the next
session; closing someone else's destroys their work in progress.

## Notes

Isolated sessions start signed out and keep no cookies, so each one signs in afresh.

## Further reading

- [User profile](https://playwright.dev/mcp/configuration/user-profile): with `--isolated`, each session
  starts fresh and nothing is written to disk.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/browser-testing-with-devtools/SKILL.md#L67) (part)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: UI changes — screenshots via Playwright MCP, first three paragraphs
  origin: unknown
  backed_by: incident
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .agents/skills/branch-ui-diff/SKILL.md
  locator: Browser concurrency
  origin: unknown
  backed_by: stated
```
