---
number: 341
id: testing/test-device-output-through-a-recording-backend
title: Test device output through a recording backend
kind: rule
summary: Put drawing, sound or other device output behind a narrow interface with a second implementation that only records the calls, and test against that.
scope: universal
applies_to: []
tags: [mocking, headless]
params: {}
requires: []
conflicts: []
related:
  - code/no-test-hooks-in-production-code
  - testing/unit-tests-run-with-the-network-off
  - testing/test-at-the-layer-that-can-see-the-behavior
enforced_by: []
status: draft
---

## Rule

When a program drives a device that a test machine does not have (a screen, a sound card, a
printer), all calls go through one narrow interface. Give it two implementations: the real one, and
one that records each call with its arguments. Choose between them in one place, by a build option
or a setting. Tests use the recording one and assert the calls.

## Why

CI has no display and no sound card. Without this, the code above the device is either not tested at
all or tested only on one person's machine.

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: docs/adrs/ADR-0006-graphics-system.md
  locator: Rationale; Backend Selection via Feature Flags
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: docs/adrs/ADR-0007-audio-system.md
  locator: Decision
  origin: unknown
  backed_by: stated
```
