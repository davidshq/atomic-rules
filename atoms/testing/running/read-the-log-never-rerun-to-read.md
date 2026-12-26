---
number: 322
id: testing/read-the-log-never-rerun-to-read
title: Read a run's output from its log
kind: rule
summary: Send a run's output to a log and read the result there; never start the run again in order to see it.
scope: universal
applies_to: []
tags: [test-runs, logs]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

Read a run's result from its log file. If the output scrolled away, was cut off, or you need another
part of it, open the log. Never start the run again to read it.

When a command fails and points at a log (a container's logs, a build log), read that log before trying
again; do not retry blindly.

## Why

A second run costs the whole run's time to recover text that already exists, and it may not give the
same result.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/testing.md
  locator: 'rule 6: "Read a run''s output from its log; never start a run again to read it"'
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .agents/skills/branch-ui-diff/SKILL.md
  locator: step 5, "read that log if it fails, don't just retry blindly"
  origin: unknown
  backed_by: stated
```
