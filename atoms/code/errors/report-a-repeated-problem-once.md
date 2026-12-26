---
number: 79
id: code/report-a-repeated-problem-once
title: Report a repeated problem once
kind: rule
summary: The first time a problem occurs in a run, log it as a warning; log its repeats at debug level, and do not show the user the same notice again.
scope: universal
applies_to: []
tags: [logging, errors]
params: {}
requires: []
conflicts: []
related:
  - code/no-success-message-after-a-failure
enforced_by: []
status: draft
---

## Rule

Within one run, identify a problem by its kind and the item it concerns. Report the first occurrence
as a warning. Log the repeats at debug level, and give their number in the summary at the end. Hold
back notices to the user in the same way.

## Why

A hundred copies of one warning hide the one that is different, and people stop reading a log or a
notice that repeats itself.

## Notes

The number in the summary was added in extraction.

## Further reading

- [Issue grouping](https://docs.sentry.io/concepts/data-management/event-grouping/): how an error tracker
  gives each event a fingerprint, so that repeats become one issue.

## In other rule sets

- [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/docs/technical/middleware-protocol.md#L377) (part)

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/manual/DATA_QUARANTINE.md
  locator: First occurrence; Repeat occurrences
  origin: unknown
  backed_by: stated
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/adr/0007-error-handling-and-rate-limiting.md
  locator: User Feedback
  origin: unknown
  backed_by: stated
```
