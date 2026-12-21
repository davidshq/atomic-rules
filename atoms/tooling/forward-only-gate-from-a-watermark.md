---
id: tooling/forward-only-gate-from-a-watermark
title: A gate on history starts at a watermark
kind: guard
summary: A check on immutable files (migrations) scans only those at or after a recorded version, so old files never need rewriting; the line is never lowered.
scope: universal
applies_to: []
tags: [gates, migrations, legacy]
params: {}
requires: []
conflicts: []
related:
  - tooling/lint-ratchet-with-a-per-file-baseline
  - database/migrations-harden-when-another-database-runs-them
  - code/every-exception-carries-its-reason
  - meta/gate-invariants-keep-judgment-in-prose
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: scripts/check-security-definer-hygiene.mjs
    locator: header comment
    origin: unknown
    backed_by: stated
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: scripts/check-task-visibility.mjs
    locator: header comment
    origin: unknown
    backed_by: stated
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: scripts/check-new-table-grants.mjs
    locator: header comment and watermark constant
    origin: unknown
    backed_by: stated
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/adr/0013-security-definer-hygiene-gate.md
    locator: Decision
    origin: unknown
    backed_by: stated
---

## Check

When a new rule applies to files that can never be edited (applied migrations, published records):

- The check scans only files at or after a recorded version, the one where the rule began. A constant
  in the script holds it, with a comment saying not to lower it.
- An individual exception is an annotation next to the statement, with a reason, in a fixed form the
  script recognizes (for example `-- <check-name>: skip <reason>` within a few lines above).
- The check runs in the push hook and in CI.

## Why

A rule cannot be applied backwards to files that may not change, and leaving it off until history is
"clean" means never turning it on. A watermark lets it start the day it is written. Not lowering the line
keeps someone from silencing a new failure by moving the start date.

## Notes

A file scan covers only files from the watermark onward, while a check against the live system covers
everything that exists. The source's decision record names its watermarked scan as the weaker kind for
that reason, and keeps catalog checks beside it.
