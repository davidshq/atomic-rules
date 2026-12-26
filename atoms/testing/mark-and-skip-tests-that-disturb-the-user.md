---
number: 299
id: testing/mark-and-skip-tests-that-disturb-the-user
title: Mark tests that disturb the user, and skip them on the workstation
kind: guard
summary: A test that opens a port, uses the clipboard or similar carries a marker; the runner skips it on the user's machine unless an opt-in variable is set.
scope: universal
applies_to: []
tags: [test-runs, desktop, clipboard, network]
params:
  markers: the kinds of disturbance marked, and how
requires: []
conflicts: []
related:
  - safety/no-runs-that-interrupt-the-user
enforced_by: []
status: draft
---

## Check

Each test that can disturb the person at the machine carries a marker: {{markers}}. The runner skips
a marked test when it runs on the user's workstation, and runs it in a VM or CI, where nobody is
disturbed. An environment variable that only the user sets turns a kind back on locally. A unit test
of the suite checks that every test calling the disturbing API carries its marker.

## Why

The rule "do not run what interrupts the user" depends on knowing which tests do. A marker puts that
knowledge in the repo, the runner applies it every time, and the unit test catches a new test that
forgot it.

## Variants

The source uses a sidecar file beside each test program, whose first line names the kind: `network:`
(opening a port makes Windows Defender Firewall ask the user, again for every new build) and
`clipboard:` (the test overwrites the user's clipboard, and the clipboard history makes it fail now and
then). Linux, WSL and CI run both.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: tools/legacy_tests/run_legacy_tests.py
  locator: host_skip
  origin: unknown
  backed_by: stated
  date: 2026-11-05
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/testing.md
  locator: '"These are the programs whose .external sidecar starts with network:"'
  origin: user
  backed_by: stated
  date: 2026-11-25
```
