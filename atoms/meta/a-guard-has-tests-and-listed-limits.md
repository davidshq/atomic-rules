---
id: meta/a-guard-has-tests-and-listed-limits
title: A guard has tests and a list of what it misses
kind: pattern
summary: Keep unit tests beside a hook and a README that states what it asks, what it refuses, its known gaps and how the user can turn it off.
scope: universal
applies_to: []
tags: [hooks, enforcement]
params: {}
requires: []
conflicts: []
related: [meta/enforce-a-rule-that-text-did-not-hold, tooling/start-a-new-check-report-only]
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: tools/hooks/README.md
    locator: table, "Tests", "Known limits", last paragraph
    origin: unknown
    backed_by: stated
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: scripts/check-task-visibility.mjs
    locator: header, known gap, accepted
    origin: unknown
    backed_by: stated
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: scripts/verify-manual-coverage-docs.mjs
    locator: selftest flag
    origin: unknown
    backed_by: stated
---

## Rule

Beside a hook, keep:

- unit tests that feed it tool calls and check its answer, run with the project's fast checks;
- a README with a table of what it asks the user about and what it refuses;
- a **known limits** paragraph: what it flags by mistake (a `grep "git add"` reads as staging) and what
  it does not catch (`git commit <path>`);
- how the user turns it off for a session, and that the agent has no flag for that.
- For a gate script with no README of its own, put the same in its header: what it checks, what it
  deliberately does not see ("known gap, accepted", with what covers it instead), and how to mark an
  exception.
- Where the repo has no test suite for its tooling, give the script a `--selftest` mode.

## Why

A hook reads the text of a command, so it is always an approximation. Tests keep a fix for one false
alarm from opening a hole elsewhere. The listed limits stop the user and the agent from believing a
rule is fully enforced when it is not.
