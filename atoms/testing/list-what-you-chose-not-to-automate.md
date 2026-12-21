---
id: testing/list-what-you-chose-not-to-automate
title: List what you chose not to automate, and why
kind: pattern
summary: Keep a table of behaviors deliberately left to manual checks, each with its reason and checklist reference, so nobody automates them by reflex.
scope: universal
applies_to: []
tags: [testing, automation, decisions]
params: {}
requires: []
conflicts: []
related:
  - docs/keep-a-not-doing-list
  - testing/keep-manual-scenarios-mapped-to-code
  - testing/screenshot-tests-capture-only-fixture-controlled-content
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/testing/TESTING.md
    locator: Explicitly do NOT automate
    origin: unknown
    backed_by: stated
---

## Rule

In the testing guide, keep a table of what the project has decided not to automate. Each row says what,
why (brittle, costly to set up, low risk, false confidence), and which manual checklist row covers it
instead. Before writing an automated test for one of them, read the row; reopening it is a decision for
the user.

## Why

Without the list, every agent that notices an uncovered behavior proposes a test for it, and the
brittle ones get written and then fight the suite. A recorded reason ends the discussion, or shows that
its premise has changed.

## Seen in practice

The source's rows include stopping the backend mid-test, email-link flows, device install prompts,
reduced-motion timing, drag-and-drop mechanics in a simulated DOM ("false confidence") and pixel diffing
of screens ("diffs on font rendering and every intentional token tweak; near-zero defect catch"). The
last is a different answer from projects that keep visual regression suites.
