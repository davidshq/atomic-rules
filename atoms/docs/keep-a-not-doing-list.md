---
id: docs/keep-a-not-doing-list
title: Keep a list of what was decided not to change
kind: rule
summary: Record each deliberate decision not to change something, with its reason, in one file; check it before proposing a change and cite what it says.
scope: universal
applies_to: []
tags: [decisions, backlog, proposals, testing, automation]
params:
  not_doing: the path of the not-doing file
requires: []
conflicts: []
related:
  - docs/keep-a-dated-decision-log
  - docs/todo-files-hold-only-open-work
  - docs/keep-a-monitor-for-worth-list
  - testing/keep-manual-scenarios-mapped-to-code
  - testing/screenshot-tests-capture-only-fixture-controlled-content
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
    date: 2026-07-18
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/agent-rules-ledger.md
    locator: not-doing entry
    origin: unknown
    backed_by: incident
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/testing/TESTING.md
    locator: Explicitly do NOT automate
    origin: unknown
    backed_by: stated
---

## Rule

When the user decides not to change something that looks like it should change (a known quirk kept,
an idea rejected, a gap accepted), record it in `{{not_doing}}`: a short heading naming the thing,
what was decided and why.

Before proposing a change, search that file for a prior decision on the same idea. If there is one,
cite it in the proposal and say what has changed since, or drop the proposal.

On a name match, open the list and read the entry. Do not propose a near-miss of a refused idea under a
new name, and do not list refused items as unfinished work in reviews or backlog scrubs.

## Why

Rejected ideas come back. Each new session, reviewer or audit finds the same "obvious" improvement and
reopens it, and the user re-argues a settled question. A list of what is deliberately not being done
answers it in one look, and keeps those items out of the to-do list.

## Seen in practice

Before the rule said so, agents proposed near-misses of refused ideas under new names, and listed refused
items as unfinished work in reviews and backlog scrubs.

## Variants

**What is not automated.** The same list, kept in the testing guide as a table of behaviors the project
has decided to leave to manual checks. Each row says what, why (brittle, costly to set up, low risk,
false confidence), and which manual checklist row covers it instead. Before writing an automated test
for one of them, read the row; reopening it is a decision for the user. Without it, every agent that
notices an uncovered behavior proposes a test for it, and the brittle ones get written and then fight
the suite.

The source's rows include stopping the backend mid-test, email-link flows, device install prompts,
reduced-motion timing, drag-and-drop mechanics in a simulated DOM ("false confidence") and pixel diffing
of screens ("diffs on font rendering and every intentional token tweak; near-zero defect catch"). The
last is a different answer from projects that keep visual regression suites.
