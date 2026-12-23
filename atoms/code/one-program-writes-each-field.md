---
id: code/one-program-writes-each-field
title: One program writes each field
kind: rule
summary: When two programs share a database, each field has one program that writes it, and the program that writes a table also owns its migrations.
scope: universal
applies_to: []
tags: [architecture, data]
params: {}
requires: []
conflicts: []
related:
  - code/send-only-the-fields-you-own
  - database/multi-step-writes-are-atomic
enforced_by: []
status: draft
---

## Rule

For each table that two programs share, write down which one writes it, field by field where needed.
The other only reads. If both need to change a value, one of them asks the other, or the job moves
to one side.

The program that writes a table also holds the migrations for it.

## Why

With two writers, nobody can say which value is right, and each undoes the other's change on its
next run.

## Further reading

- [Integration database](https://martinfowler.com/bliki/IntegrationDatabase.html): what it costs when
  several applications share one database.

## Sources

```yaml
- repo: davidshq/mac-curate
  commit: fad532efef24
  path: docs/DECOUPLING.md
  locator: Decisions; Move curation schema ownership to mac-curate
  origin: unknown
  backed_by: stated
```
