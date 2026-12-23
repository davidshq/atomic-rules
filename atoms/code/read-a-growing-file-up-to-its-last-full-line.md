---
id: code/read-a-growing-file-up-to-its-last-full-line
title: Read a growing file only up to its last full line
kind: rule
summary: When you follow a file that another program appends to, process only up to the last newline, and save the position after the work is stored.
scope: universal
applies_to: []
tags: [files, data-loss]
params: {}
requires: []
conflicts: []
related:
  - code/write-state-files-atomically
  - code/keep-the-raw-data-and-rebuild-the-rest
enforced_by: []
status: draft
---

## Rule

When a program follows a line-based file that another program is still writing, such as a log or a
transcript:

- Read from the saved position, and process only up to the last newline. Leave a part line at the end
  for the next read.
- Save the new position only after the lines are stored, and only ever at the end of a line.
- If the file is now shorter than the saved position, it was cut or replaced: start again from the
  beginning.
- Read a long backlog in pieces of a fixed size, not all at once.

## Why

The writer may be halfway through a line when you read. That half fails to parse or is stored as it
is, and the rest of the line arrives later as a second broken piece. A position saved before the
work is stored loses lines when the program stops in between.

## Notes

If the program stops after storing the lines and before saving the position, the next run reads them
again. Where a repeat does harm, store both in one transaction or skip lines already stored. Added
here, not in the source.

## Sources

```yaml
- repo: davidshq/chronicle
  commit: 454d9554bbd1
  path: CLAUDE.md
  locator: The capture engine; Key Design Decisions, "Restart-safe capture"
  origin: unknown
  backed_by: stated
- repo: davidshq/chronicle
  commit: 454d9554bbd1
  path: src/capture/engine.rs
  locator: sync_file
  origin: unknown
  backed_by: stated
```
