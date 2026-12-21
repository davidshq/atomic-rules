---
id: docs/keep-a-not-doing-list
title: Keep a list of what was decided not to change
kind: rule
summary: Record each deliberate decision not to change something, with its reason, in one file; check it before proposing a change and cite what it says.
scope: universal
applies_to: []
tags: [decisions, backlog, proposals]
params:
  not_doing: the path of the not-doing file
requires: []
conflicts: []
related: [docs/keep-a-dated-decision-log, docs/todo-files-hold-only-open-work, docs/keep-a-monitor-for-worth-list]
enforced_by: []
status: draft
sources:
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: AGENTS.md
    locator: Documentation, second bullet
    origin: unknown
    backed_by: stated
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: openspec/config.yaml
    locator: rules.proposal, third rule
    origin: unknown
    backed_by: stated
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: .cursor/rules/not-doing.mdc
    locator: whole rule
    origin: unknown
    backed_by: incident
    date: '2026-07-18'
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/agent-rules-ledger.md
    locator: not-doing entry
    origin: unknown
    backed_by: incident
---

## Rule

When the user decides not to change something that looks like it should change (a known quirk kept,
an idea rejected, a gap accepted), record it in `{{not_doing}}`: a short heading naming the thing,
what was decided and why.

Before proposing a change, search that file for a prior decision on the same idea. If there is one,
cite it in the proposal and say what has changed since, or drop the proposal.

On a name match, open the list and read the entry. Do not propose a near-miss of a refused idea under
a new name, and do not list refused items as unfinished work in reviews or backlog scrubs. Agents did
both in the second source before the rule said so.

## Why

Rejected ideas come back. Each new session, reviewer or audit finds the same "obvious" improvement and
reopens it, and the user re-argues a settled question. A list of what is deliberately not being done
answers it in one look, and keeps those items out of the to-do list.
