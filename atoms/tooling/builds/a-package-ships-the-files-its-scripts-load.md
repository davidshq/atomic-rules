---
number: 356
id: tooling/a-package-ships-the-files-its-scripts-load
title: A package ships the files its scripts load
kind: rule
summary: When you add or move a script in a package, add every file it loads, and run it from the unpacked package before release.
scope: universal
applies_to: []
tags: [packaging, release]
params: {}
requires: []
conflicts: []
related:
  - testing/clean-machine-check-when-packaging-changed
  - tooling/derive-the-allowlist-from-the-artifact
enforced_by: []
status: draft
---

## Rule

When a script is added to a package's file list or moved, find the files it sources, imports or
reads, and list those too. Then unpack the built package in an empty folder and run the script
there.

## Why

In the source tree every file is present, so nothing fails there. The package looks complete, and
breaks on the user's machine at the first load.

## Further reading

- [package.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-json): the `files` list decides
  what is included when the package is installed.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: Summary, item 53
  origin: unknown
  backed_by: incident
```
