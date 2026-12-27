---
number: 345
id: testing/test-path-checks-on-a-real-folder
title: Test path checks on a real folder
kind: rule
summary: Test a guard against path traversal in a real temporary folder with real `..` paths and a symlink that leads out, not with a mocked file system.
scope: universal
applies_to: []
tags: [security, mocking, files]
params: {}
requires: []
conflicts: []
related:
  - testing/test-sql-against-a-real-database
  - safety/check-the-path-before-a-recursive-delete
enforced_by: []
status: draft
---

## Rule

For code that must keep file access inside one folder, the test creates that folder under the
system's temporary folder and tries to get out: with `..`, with an absolute path, with a sibling
whose name begins the same (`images-old` beside `images`), and through a symlink inside the folder
that points outside.

## Why

With a mocked file system the test compares strings, and so repeats the assumption the guard makes.
Symlinks and similar names are exactly what that assumption leaves out.

## Notes

The absolute path and the sibling folder were added in extraction.

## Further reading

- [OWASP: Path Traversal](https://owasp.org/www-community/attacks/Path_Traversal): the forms such an attack
  takes, encoded ones included.

## In other rule sets

- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/TEST-EXAMPLES.md#L173)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/agent-security-hardening/SKILL.md#L146) (part)

## Sources

```yaml
- repo: davidshq/mac-curate
  commit: fad532efef24
  path: docs/TEST_SUITE_REVIEW.md
  locator: Edit (weak / over-mocked)
  origin: unknown
  backed_by: stated
```
