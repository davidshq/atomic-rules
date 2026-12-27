---
number: 376
id: tooling/one-script-sets-the-version-everywhere
title: One script sets the version everywhere
kind: rule
summary: When the version stands in more than one file, a script updates them all from one argument and then checks that they agree; nobody edits one by hand.
scope: universal
applies_to: []
tags: [release, versioning]
params: {}
requires: []
conflicts: []
related:
  - workflow/settle-the-version-before-the-merge
  - tooling/stamp-each-build
  - docs/never-hand-edit-generated-files
enforced_by: []
status: draft
---

## Rule

When the version stands in more than one file, best is to make one file hold it, with all others
reading it. Where that is not possible, keep a script that takes the new version, checks its format,
writes it into each file on its list and searches for places that still hold the old one. It has a
dry run. A new file that carries the version is added to the script in the same change.

## Why

A version set by hand is missed in one file, and the program then reports a version that it is not.

## Notes

The advice to prefer a single file was added in extraction.

## In other rule sets

- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/docs/releasing.md#L50)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/CONTRIBUTING.md#L529) (part)

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/VERSIONING.md
  locator: Version Number Locations; Automated Version Update
  origin: unknown
  backed_by: stated
```
