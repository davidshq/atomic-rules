---
number: 362
id: tooling/drive-a-terminal-program-through-a-pty
title: Drive an interactive terminal program through a pseudo-terminal
kind: procedure
summary: To test a full-screen terminal program without a terminal, run it in a pty, answer its queries, send one key per write, and read a rendered screen.
scope: stack
applies_to: [terminal]
tags: [terminal, tui, testing]
params: {}
requires: []
conflicts: []
related:
  - safety/try-writing-commands-on-a-clone-first
  - testing/wait-on-state-and-freeze-the-clock
enforced_by: []
status: draft
---

## Steps

When you have to operate a full-screen terminal program from a session that has no terminal:

1. Start it in a pseudo-terminal (pty) of a fixed size, with a script that both reads and writes. If
   the program has a plain command for the same job, use that instead.
2. Answer the questions it asks the terminal at startup, such as the background color and the cursor
   position. Many programs wait for the reply, and look as if they print nothing.
3. Send one key per write. Keys that arrive together can be read as one unknown key and dropped.
   Only a text field takes a whole string.
4. Read the screen through a terminal emulator library that keeps a grid of cells. The program sends
   only what changed, so the raw output with its escape codes removed is not the screen.
5. After each step, read the screen, find the target by its text, and move to it. Do not play back a
   fixed list of keys: rows move as work is done.
6. Before an action that writes, rehearse the run up to that point and quit without applying it.
7. Confirm each action from what the screen says. Long names are shortened there, so match a
   distinctive part.

In the report, show the screens you acted on.

## Why

Each of these failures is silent. A program that waits for a reply looks like one that printed
nothing, dropped keys look like keys that had no effect, and a list of keys that has drifted acts on
the wrong row.

## Notes

The source met these with a program built on a Go terminal library. The details of the startup
questions and of key handling differ between libraries.

## Further reading

- [pyte](https://pyte.readthedocs.io/en/latest/): an in-memory terminal emulator library, made for
  reading the screens of terminal programs.

## In other rule sets

- [earendil-works/pi](https://github.com/earendil-works/pi/blob/2792f475002666ecf0cc16ac97d1f8db976778cb/.pi/skills/interactive-testing.md#L8) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/ruledex
  commit: a2caa6ddc7c8
  path: .claude/skills/ruledex-sandbox-run/SKILL.md
  locator: Driving the TUI headlessly; Reporting
  origin: unknown
  backed_by: stated
  date: 2026-08-18
```
