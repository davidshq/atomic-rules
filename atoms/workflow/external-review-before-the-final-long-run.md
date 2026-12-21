---
id: workflow/external-review-before-the-final-long-run
title: The review comes before the final long run
kind: rule
summary: Wait for the pull request's review and commit its fixes before starting the long pre-merge run, so that the run tests the final code once.
scope: universal
applies_to: []
tags: [release, code-review, test-runs]
params:
  review_wait: how long to wait for a review before asking
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: .claude/skills/release/SKILL.md
    locator: section 4, item 3
    origin: user
    backed_by: incident
    date: 2026-12-16
---

## Rule

Open the pull request, wait for its review, and fix what it finds that is real. Only when those fixes
are committed is the code final; start the long pre-merge run then. If no review has come
{{review_wait}} after the pull request opened, ask the user whether to wait. Do the release paperwork
while the review is awaited.

## Why

A review's fixes change the code, and changed code needs the run again.

## Seen in practice

A pre-merge run took three and a quarter hours. The review's fixes then changed the compiler, and
every step ran again for another three and a quarter hours.

## Variants

The source waits one hour for an automated reviewer.
