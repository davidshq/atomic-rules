---
id: workflow/check-the-existing-tool-before-building-a-new-check
title: Check the existing tools before proposing a new check
kind: rule
summary: Before proposing a gate, script or check, read what the neighboring gate actually runs and confirm the tool does not already do it.
scope: universal
applies_to: []
tags: [tooling, gates, verification]
params: {}
requires: []
conflicts: []
related:
  - workflow/no-unrequested-hardening
  - sourcing/reproduce-a-mechanism-before-asserting-it
  - meta/gate-invariants-keep-judgment-in-prose
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/verify-before-building.mdc
    locator: first and last paragraphs
    origin: unknown
    backed_by: incident
    date: 2026-09-01
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/agent-rules-ledger.md
    locator: verify-before-building entry
    origin: unknown
    backed_by: incident
---

## Rule

Before proposing or writing a new gate, script or check:

- read what the adjacent gate actually runs, instead of assuming from its name;
- confirm that the tool in use does not already do it;
- check that the new check would not fail on a workflow the project requires.

## Why

The usual failure is one of order: the checking happens, but in review, after the building. A minute of
reading what exists comes first.

## Seen in practice

In one session, an agent proposed adding a database advisor to a check that, read for a minute, turned
out to be text matching and lint with no database. It proposed reconciling migration versions, which two
existing commands already do and a document already gated on. And it shipped a 130-line integrity script
that would have failed the annotation edits another check requires. All three were findable by reading
first.
