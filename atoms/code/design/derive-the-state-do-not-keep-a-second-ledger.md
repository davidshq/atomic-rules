---
number: 35
id: code/derive-the-state-do-not-keep-a-second-ledger
title: Derive what is installed from the files, not from a ledger
kind: rule
summary: Work out what is deployed or installed from the files at the destination; keep no separate record that the destination cannot confirm.
scope: universal
applies_to: []
tags: [state, design, drift]
params: {}
requires: []
conflicts: []
related:
  - code/outside-ids-are-a-cache-not-an-identity
  - testing/drift-checks-read-both-sides
  - docs/keep-a-not-doing-list
enforced_by: []
status: draft
---

## Rule

When a tool needs to know what it put somewhere (which files, from which version), let it read that
from the destination: the files themselves, their hashes, or a marker that the tool writes into
them.

Do not keep a separate record, written at deploy time, of facts that the destination cannot confirm.
If a record is needed for speed, treat it as a cache: it can be rebuilt from the destination, and
the destination wins when the two differ.

## Why

The files at the destination get edited, moved and deleted without telling the tool. From then on a
separate record is wrong, and nothing shows it.

## Notes

The source states this as the reason for refusing a lockfile in one tool. A package manager makes
the other choice, and its lockfile does a job this rule does not cover: it says what should be
installed, not what is. The advice on a cache was added in extraction.

## Further reading

- [Purpose of Terraform state](https://developer.hashicorp.com/terraform/language/state/purpose): the
  other side; why this tool cannot do without a record of its own.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/ruledex
  commit: a2caa6ddc7c8
  path: AGENTS.md
  locator: Do not build a package manager, "the installed file is the record"
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/ruledex
  commit: a2caa6ddc7c8
  path: TODO.md
  locator: Deliberately not doing, first item
  origin: unknown
  backed_by: stated
```
