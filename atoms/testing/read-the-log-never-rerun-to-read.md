---
id: testing/read-the-log-never-rerun-to-read
title: Read a run's output from its log
kind: rule
summary: Send a run's output to a log and read the result there; never start the run again in order to see it.
scope: universal
applies_to: []
tags:
- test-runs
- logs
requires: []
conflicts: []
related: []
enforced_by: []
params: {}
status: draft
sources:
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/testing.md
  locator: 'rule 6: "Read a run''s output from its log; never start a run again to read it"'
  origin: unknown
  backed_by: stated
---

## Rule

Read a run's result from its log file. If the output scrolled away, was cut off, or you need another
part of it, open the log. Never start the run again to read it.

## Why

A second run costs the whole run's time to recover text that already exists, and it may not give the
same result.
