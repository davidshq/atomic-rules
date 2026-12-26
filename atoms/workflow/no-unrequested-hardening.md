---
number: 482
id: workflow/no-unrequested-hardening
title: 'No scope creep: make no defensive changes nobody asked for'
kind: rule
summary: Do not pin values, add gates or harden things outside the request; that is scope you invented. Propose it instead, with what it would prevent.
scope: universal
applies_to: []
tags: [scope, hardening, discipline, scope-creep]
params: {}
requires: []
conflicts: []
related:
  - workflow/check-the-existing-tool-before-building-a-new-check
  - workflow/preserve-behavior-unless-authorized
  - workflow/ask-before-structural-churn
enforced_by: []
status: draft
---

## Rule

Pinning a value, adding a gate or "hardening" something outside the request is scope you invented. Do
not do it as part of the task. If it seems worth doing, propose it separately and say what failure it
would prevent.

## Why

Defensive changes look free and are not. Each one is a change nobody asked for, with its own way to be wrong.

## Seen in practice

An agent pinned a platform setting to its current default during an upgrade. The pin changed nothing,
because the default already matched, and the setting was due to be removed weeks later, which made the
explicit key a scheduled breakage. It was reverted in review. Its rationale was also backwards: the
safeguard it was meant to support did not depend on that default.

## Further reading

- [Yagni](https://martinfowler.com/bliki/Yagni.html): do not build now what is only presumed to be needed
  later.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/verify-before-building.mdc
  locator: third paragraph
  origin: unknown
  backed_by: incident
  date: 2026-09-01
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: verify-before-building and supabase-cli-2116-upgrade entries
  origin: unknown
  backed_by: incident
- repo: o19s/splainer-search
  commit: 5a5abc63cdbf
  path: .cursor/rules/GENERAL.md
  locator: first bullet
  origin: user
  backed_by: stated
```
