---
number: 48
id: code/hold-back-a-suspicious-update
title: Hold back a suspicious update
kind: rule
summary: When an import would change a stored record in an implausible way, put the new version aside with the reason and keep the old one until it is checked.
scope: universal
applies_to: []
tags: [data, import]
params: {}
requires: []
conflicts: []
related:
  - code/a-missing-record-is-not-a-delete
  - code/validate-at-the-boundary
  - code/keep-the-raw-data-and-rebuild-the-rest
enforced_by: []
status: draft
---

## Rule

Before data from an outside source overwrites a stored record, compare the two. If the change is
implausible (a text that is now empty, a count that halved, a price from zero to a large sum), store
the new version in a holding table with the reason, and leave the record as it is.

- Write the rules down as a short list with their thresholds.
- Where a bulk endpoint is known to leave values out, look the single item up again before holding
  it.
- A new record has nothing to compare with, and passes.

## Why

A changed page or a faulty response gives data that is valid in form and wrong in content. A schema
check lets it through, and it replaces good data in every record at once.

## Seen in practice

A bulk lookup returned a count of zero for items whose single lookup gave the real number.

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/manual/DATA_QUARANTINE.md
  locator: How It Works; Suspicious Data Rules
  origin: unknown
  backed_by: incident
```
