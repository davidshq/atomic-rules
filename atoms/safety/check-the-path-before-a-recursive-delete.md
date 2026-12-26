---
number: 228
id: safety/check-the-path-before-a-recursive-delete
title: Check the path before a recursive delete
kind: rule
summary: Before deleting a folder tree, check that the path is not empty, not the root, not a link, and exactly the folder you expect; else stop.
scope: universal
applies_to: []
tags: [deletion, files, scripts]
params: {}
requires: []
conflicts: []
related:
  - safety/destructive-test-helpers-check-the-database-name
  - bash/quote-expansions-and-build-lists-in-arrays
enforced_by: []
status: draft
---

## Rule

Before code deletes a folder and its contents, it checks the path, right before the delete:

- it is not empty, and not `/`;
- it is exactly the expected folder, compared as a whole and not by its beginning;
- it is a real folder, not a link to another place.

If a check fails, stop with a message that shows both paths. Check a path that is written in the
script too, because a setting may replace it.

In a shell script, also write the variable as `"${dir:?}"` in the delete itself, so that the shell stops
when it is empty or not set. That does not replace the other checks.

## Why

With an empty variable, `rm -rf "$dir"/*` means every folder on the machine. If the folder is a
link, the same command empties the folder it points to.

## Notes

The source also resolves each item inside the folder, because it holds that deleting a link deletes
its target. It does not: `rm -rf` on a link removes only the link. The case that does harm, where
the folder itself is a link, was run and is what the third check covers.

Added in review (2026-12-23), not in the source: the form `"${dir:?}"`.

## Further reading

- [ShellCheck SC2115](https://www.shellcheck.net/wiki/SC2115): use `"${var:?}"` so that the path never
  becomes `/*`.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_PATTERNS.md
  locator: 'Pattern: Validate Paths Before Deletion Operations; Pattern: Protect Against Symlink Attacks in Deletion Operations'
  origin: unknown
  backed_by: stated
```
