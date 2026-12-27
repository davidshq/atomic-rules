---
number: 290
id: testing/golden-files-change-only-on-purpose
title: Golden files change only on purpose
kind: rule
summary: Regenerate stored expected output only for a change meant to alter it, read the whole diff, and say in the change why the output differs.
scope: universal
applies_to: []
tags: [snapshots, regressions]
params: {}
requires: []
conflicts: []
related:
  - testing/never-weaken-a-check-to-make-it-pass
enforced_by: []
status: draft
---

## Rule

When a test that compares with a stored file fails, first decide whether the output was meant to
change. If not, fix the code. If it was, regenerate the files with the project's command, read the
diff of every one, and state the reason in the change.

## Why

One command makes every such test pass, whatever the output is. The review of the regenerated files
is the only part of this test that checks anything.

## Notes

The source asks to regenerate only for intended changes. Reading the diff and stating the reason
were added in extraction.

## Further reading

- [Jest: Snapshot Testing](https://jestjs.io/docs/snapshot-testing): commit the stored output and review it like
  code.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/commands/flutter-test.md#L128)

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: docs/TESTING.md
  locator: Golden Tests
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/dev/TESTING.md
  locator: CI visual review workflow
  origin: unknown
  backed_by: stated
```
