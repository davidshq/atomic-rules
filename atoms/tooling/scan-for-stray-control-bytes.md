---
number: 387
id: tooling/scan-for-stray-control-bytes
title: Scan tracked files for stray control bytes
kind: guard
summary: A script that flags bytes 0x00 to 0x1F other than tab, LF and the CR of CRLF in tracked text files, skipping byte-exact fixtures.
scope: universal
applies_to: []
tags: [escaping, ci, encoding]
params: {}
requires: []
conflicts: []
related:
  - tooling/no-backslash-text-through-the-shell
enforced_by: []
status: draft
---

## Check

A script reports every byte from 0x00 to 0x1F, other than tab, LF and the CR of a CRLF, in tracked
text files. It skips files marked `-text` in `.gitattributes` (byte-exact test inputs, recorded
outputs) and binary files. It exits 1 on any finding.

## Why

Text passed through a shell can lose a backslash, and an interpreter then writes `\v`, `\r` or `\1`
into the file as a control byte. Nothing shows it in an editor. A scan catches it before it is
committed, wherever it came from.

## Further reading

- [Trojan Source](https://trojansource.codes/): characters that no editor shows can also change what
  code means; those are Unicode ones, outside this scan's range.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: tools/repo_check/check_repo.py
  locator: module docstring, "Rule 7"
  origin: unknown
  backed_by: stated
```
