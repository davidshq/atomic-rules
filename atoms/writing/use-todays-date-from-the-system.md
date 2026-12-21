---
id: writing/use-todays-date-from-the-system
title: Take today's date from the system
kind: rule
summary: Use today's date, with its four-digit year, from the environment or the system clock for dates, examples and search ranges; never assume a year.
scope: universal
applies_to: []
tags: [dates, documentation, search]
params: {}
requires: []
conflicts: []
related: [docs/describe-the-present-not-the-history]
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/use-system-date.mdc
    locator: whole rule
    origin: unknown
    backed_by: stated
    date: '2026-06-17'
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/agent-rules-ledger.md
    locator: use-system-date entry
    origin: unknown
    backed_by: stated
---

## Rule

For "last updated" fields, examples, fixtures and the year range of a web search, use today's date from
the environment the agent is given, or from `date +%Y-%m-%d`. Write the full four-digit year. Historical
documents keep the date they actually describe.

## Why

A model defaults to a year from its training data, so it writes past years into fresh documents and
searches for out-of-date results.
