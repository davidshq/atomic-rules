---
number: 71
id: code/tail-only-full-lines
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
  - code/atomic-file-writes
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
  Where handling a line twice does harm, store both in one transaction or skip lines already stored.
- Save the file's identity (on Linux and macOS its device and inode) with the position. If it has
  changed, or the file is now shorter than the position, the file was replaced or cut: start again
  from the beginning.
- Read a long backlog in pieces of a fixed size, not all at once.

## Why

The writer may be halfway through a line when you read. That half fails to parse or is stored as it
is, and the rest of the line arrives later as a second broken piece. A position saved before the
work is stored loses lines when the program stops in between.

## Notes

If the program stops after storing the lines and before saving the position, the next run reads them
again. The guard against that was added here, not in the source.

Added in review (2026-12-23), not in the source: the file's identity. In a test, a rotated log had
already grown past the saved position, so its length showed nothing.

Corrected in review (2026-12-27): the guard against handling a line twice moved from these notes to the rule.

## Further reading

- [Fluent Bit, tail input](https://docs.fluentbit.io/manual/data-pipeline/inputs/tail): a log reader that
  stores the inode and the offset of each file.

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
