---
id: testing/a-fake-command-answers-every-call
title: A fake command answers every call
kind: rule
summary: A stand-in for a command line tool handles each form in which the code calls it, prints the real output format, and fails loudly on any other call.
scope: universal
applies_to: []
tags: [mocking, shell]
params: {}
requires: []
conflicts: []
related:
  - testing/mocks-match-the-real-shape
  - testing/restore-global-state-even-when-a-test-fails
enforced_by: []
status: draft
---

## Rule

Before you write a fake for a command, search the code for every call of it, and note the options of
each, fallbacks and later checks included.

- Handle each of those forms, with output copied from the real command.
- End every branch with an explicit exit. Any other call prints its arguments and fails. It never
  goes on to the real command.
- If the fake changes its answer after a number of calls, count the calls of the whole run, not only
  those of the step under test.
- Keep it in one shared helper, not in a copy in each test.

## Why

The code often calls a tool in two ways, for example with an option first and without it as a
fallback. A fake that knows one of them sends the other to the real tool, which hangs, fails or
changes the machine that runs the tests.

## Notes

The source lets unknown calls through to the real command, and names the hangs that follow. Failing
on them was added in extraction.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/testing/TEST_PATTERNS.md
  locator: '6. Mock Setup and Cleanup; 19. Mock All Commands Used by Recovery Verification; 24. Mock Counter Design: Account for All Phases When Testing Specific Behavior'
  origin: unknown
  backed_by: incident
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/testing/TEST_MAINTENANCE.md
  locator: Common Mock Pattern Issues
  origin: unknown
  backed_by: incident
```
