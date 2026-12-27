---
number: 224
id: safety/anonymize-a-log-before-reading-it
title: Anonymize a log before reading it
kind: rule
summary: When a log from a real system holds addresses, host names or other private data, run the project's anonymizer first and read only its output.
scope: universal
applies_to: []
tags: [privacy, logs]
params:
  anonymizer: the command that writes an anonymized copy of a log
requires: []
conflicts: []
related:
  - safety/nothing-private-in-the-repo
  - safety/mask-local-paths-when-recording-output
enforced_by: []
status: draft
---

## Rule

Before analyzing a log or a capture from a real system, run `{{anonymizer}}` on it and work from the
result only. Do not open the original, and do not quote it. If the anonymized file no longer holds
what the question needs, say so instead of falling back to the original.

## Why

What an agent reads goes into its context, and from there into replies, notes and committed
documents. Data that was removed before reading cannot leak later.

## Notes

Level of generalization: the source is a one-line command for one log file. That the original is not
opened, and what to do when the copy is not enough, were added in extraction.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/analyze-vpn.md
  locator: whole command
  origin: user
  backed_by: stated
```
