---
number: 95
id: code/atomic-file-writes
title: 'Atomic file writes: write a temporary file, then rename it over the old one'
kind: rule
summary: Write a state or config file to a temporary file in the same folder, flush it, then rename it over the old one, so a crash never leaves half a file.
scope: universal
applies_to: []
tags: [files, data-loss]
params: {}
requires: []
conflicts: []
related:
  - code/no-success-message-after-a-failure
enforced_by: []
status: draft
---

## Rule

Write a file that the program reads back later (state, configuration, an index, saved offsets) in
three steps: write a temporary file in the same folder, flush it to disk (`fsync`), then rename it over
the old one. Check each step, and report a failure of any. Use the project's helper if it has one.

The flush may be left out only for a file that the program can rebuild.

The result is a new file. Give the temporary file the permissions of the old one before you write to
it, or a private file becomes readable by others. If the path may be a symlink, resolve it first, or
the rename replaces the link and leaves its target as it was.

## Why

Writing in place empties the file first. A crash or a full disk at that moment leaves a short or
empty file where a good one was. A rename within one folder either happens or does not.
Without the flush, a power failure can leave the new name on a file whose content was never written.

## Variants

Another source wraps this in two helpers and forbids the plain write call. Its tool compares only
the source file with its index, never the stored copy, so a copy cut short by a crash would be
reported as unchanged on every later run.

## Notes

The temporary file must be on the same file system as the target, or the rename becomes a copy. The
advice on flushing was added in extraction, not in the sources.

Corrected in review (2026-12-23): the flush was asked for only where losing the latest write matters,
but without it the file itself can be left empty or short.

Added in review (2026-12-23), not in the sources: the paragraph on permissions and symlinks. Both were
seen in a test.

## Further reading

- [rename(2)](https://man7.org/linux/man-pages/man2/rename.2.html): an existing target is replaced
  atomically.
- [fsync(2)](https://man7.org/linux/man-pages/man2/fsync.2.html): what the flush covers; the entry in the
  folder needs a flush of its own.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/rules/code-patterns.mdc
  locator: first bullet
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: CLAUDE.md
  locator: Atomic File Writes
  origin: unknown
  backed_by: stated
- repo: davidshq/chronicle
  commit: 454d9554bbd1
  path: CLAUDE.md
  locator: Key Design Decisions, "Restart-safe capture"
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/ruledex
  commit: a2caa6ddc7c8
  path: AGENTS.md
  locator: Store writes go through `internal/fsx`
  origin: unknown
  backed_by: stated
  date: 2026-08-09
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_PATTERNS.md
  locator: 'Pattern: Atomic File Writes'
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/adr/0012-atomic-file-operations.md
  locator: Decision
  origin: unknown
  backed_by: stated
```
