---
number: 524
id: review/account-for-every-file
title: A review accounts for every changed file
kind: rule
summary: List the changed files first, mark each as reviewed or skipped with a reason, and end with what the review could not see.
scope: universal
applies_to: []
tags: [reporting, coverage, honesty]
params: {}
requires: []
conflicts: []
related:
  - review/findings-first-by-severity
  - review/review-means-report
  - testing/record-only-what-ran
enforced_by: []
status: draft
---

## Rule

When you review a change:

1. List the changed files from git before you start, new and deleted ones included.
2. Read each one, or skip it and note why: generated, a lockfile, only moved. A file you only skimmed is not
   reviewed. Do not stop at the first serious finding.
3. After the findings, say how many of the files you reviewed, and name each skipped file or group of files
   with its reason.
4. Say what the review could not show, such as behavior that you did not run, or callers in another repo.

If the change is too large to read in full, review it in parts, and say where you stopped. Never present a
review of some of the files as a review of the change.

For a change of a few files that you read in full, one line is enough: "Read all 4 files; ran nothing."

## Why

A reviewer that meets a large diff reads some files closely and skims the rest, and its report looks the
same either way. The user then takes silence about a file to mean that it is fine.

## Sources

```yaml
- repo: alibaba/open-code-review
  commit: a5f10efa1469
  path: skills/open-code-review-delegate/SKILL.md
  locator: '"Coverage is mandatory"; the step before reporting'
  origin: unknown
  backed_by: stated
```
