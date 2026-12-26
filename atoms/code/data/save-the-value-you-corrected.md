---
number: 82
id: code/save-the-value-you-corrected
title: Use the corrected value, not the one you checked
kind: rule
summary: When validation fills in a default, converts or limits a value, the rest of the program must receive the corrected value, and a test must show it does.
scope: universal
applies_to: []
tags: [validation, configuration]
params: {}
requires: []
conflicts: []
related:
  - code/validate-at-the-boundary
  - code/read-settings-through-one-module
enforced_by: []
status: draft
---

## Rule

A validation that changes a value (a default, a conversion, a limit) returns the changed value or
stores it where the program reads it, as its last step. Test it from the outside: give a wrong
value, then read the setting the way the program does.

## Why

The function corrects its own copy, logs that it did, and the program goes on with the original. The
log then says the opposite of what happened.

## Seen in practice

Defaults and limits were applied to a local variable, while the global setting kept the invalid
value.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: lesson 11, Always Persist Corrected Values After Validation
  origin: unknown
  backed_by: incident
```
