---
number: 236
id: safety/no-runs-that-interrupt-the-user
title: No run on the user's machine that can interrupt the user
kind: rule
summary: Do not start a run on the user's machine that can raise a system dialog, open a window or take focus; try one case first.
scope: universal
applies_to: []
tags: [test-runs, desktop]
params:
  isolated_runner: where such programs run instead
requires: []
conflicts: []
related:
  - testing/heavy-runs-off-the-workstation
enforced_by:
  - testing/mark-and-skip-tests-that-disturb-the-user
status: draft
---

## Rule

Never run on the user's machine a program that can make the operating system ask the user something,
open a window on their desktop, take keyboard focus, or overwrite their clipboard, unless the user has
agreed to it. Run such programs on {{isolated_runner}}.

Before a long run on the user's machine, check with one case that reaches the risky path: a program
that starts a child process, opens a port, shows a window, or writes the clipboard. Hiding the parent
does not hide its children.

## Why

The user is working at that machine. A dialog that waits for an answer stalls the run and interrupts
them, and a window that flashes for every test case does so for as long as the run lasts. A test that
writes the clipboard overwrites what they copied, and the system's clipboard history can make the
test itself fail now and then.

## Seen in practice

A recording run of about two and a half hours ran on the user's machine on a hidden desktop. Nearly
every case ended by starting a shell command, and each one flashed a console window on the user's real
desktop.

## Variants

On Windows, a program that opens a network port makes the firewall ask for permission, and every new
build is a new executable, so it asks again. The source marks such test programs with a sidecar file,
skips them on a Windows host and runs them in a VM. A program that listens on the loopback address
only was found to raise no prompt.

## Notes

Added in review (2026-12-26), not in the source: the exception for what the user has agreed to.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/testing.md
  locator: '"Never run a program on the host that can make Windows ask the user something"'
  origin: user
  backed_by: stated
  date: 2026-11-25
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/testing.md
  locator: '"The hidden desktop does not hide SHELL"'
  origin: user
  backed_by: incident
  date: 2026-11-06
```
