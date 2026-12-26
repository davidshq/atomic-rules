---
number: 467
id: workflow/check-which-build-is-running-before-diagnosing
title: Check which build is running before diagnosing
kind: rule
summary: When the user reports how the installed program behaves, first find out which build they are running, before looking for a cause in the source.
scope: universal
applies_to: []
tags: [diagnosis, builds]
params: {}
requires: []
conflicts: []
related:
  - tooling/stamp-each-build
  - testing/confirm-a-red-before-blaming-the-code
enforced_by: []
status: draft
---

## Rule

When the user reports how an installed or running program behaves, first find out which build it is,
from its version, commit and build time. Compare that with the source you are reading. Only then
look for a cause.

The same holds for your own runs: make sure the build you test holds the latest changes. After
installing a build, check that the install took effect, and say if something needs a restart or a
reload to pick it up.

## Why

A fix that is in the source but not in the installed build looks like a fix that does not work. The
search for a cause then goes on in code that was never run.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Verification, "When <user> reports extension behaviour..."
  origin: unknown
  backed_by: stated
  date: 2026-09-23
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Verification, "After a source change, rebuild and reinstall"
  origin: unknown
  backed_by: stated
  date: 2026-09-23
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: .cursor/rules/qb64pe-compile.mdc
  locator: item 1
  origin: unknown
  backed_by: stated
```
