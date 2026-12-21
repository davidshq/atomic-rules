---
id: tooling/gate-on-an-allowlist-of-expected-findings
title: Gate on an allowlist of expected findings
kind: guard
summary: When a scanner reports many findings that are by design, a script allows those declared shapes and fails on anything else; nobody reads the wall.
scope: universal
applies_to: []
tags: [security, gates, scanners]
params: {}
requires: []
conflicts: []
related: [meta/gate-invariants-keep-judgment-in-prose, tooling/lint-ratchet-with-a-per-file-baseline]
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/skills/production-cloud-promotion/SKILL.md
    locator: Phase 3, advisors is a gate, not a read
    origin: unknown
    backed_by: incident
    date: '2026-09-02'
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/agent-rules-ledger.md
    locator: public-table-grant-shapes entry
    origin: unknown
    backed_by: incident
    date: '2026-09-02'
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: scripts/verify-prod-advisors.sh
    locator: header comment
    origin: unknown
    backed_by: incident
    date: '2026-09-02'
---

## Check

- When a scanner (a security advisor, a privilege report) returns a long list in which most findings are
  intended, do not review it by eye. A script filters the output against a declared allowlist of the
  expected shapes and exits non-zero on anything outside it.
- The step that needs the scan (a production push, CI) requires that script to exit 0; reading its
  output is not enough.
- Assert an allowlist of what may exist, not a deny-list of what may not. A deny-list catches only what
  someone thought to name.

The script's own header names the cause: someone reviewing 153 warnings correctly recognizes the
dominant pattern and stops reading. That is a signal-to-noise failure, not a discipline failure, so the
fix is an allowlist, not more diligence.

## Why

In the source, the platform's security advisor returned about 153 warnings, about 143 of them the
project's documented design. Ten real ones, functions callable without signing in, sat inside that wall
unnoticed. Separately, a deny-list of table privileges missed one privilege on 54 tables and write
access for anonymous users on about 60 production tables, because nobody had named those.

## Notes

A failure can have more than one shape. The source checks effective privileges in the catalog (wrong
privileges) and, separately, that each new migration writes its grants out (missing declaration),
because a platform change could strip defaults that made local checks pass.
