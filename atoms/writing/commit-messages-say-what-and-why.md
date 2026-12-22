---
id: writing/commit-messages-say-what-and-why
title: A commit message says what changed and why
kind: rule
summary: A subject of about 50 characters that completes "If applied, this commit will ...", and a body wrapped at 72 that names the specific behaviors, files or fixes.
scope: universal
applies_to: []
tags: [commit-messages]
params: {}
requires: []
conflicts: []
related:
  - git/read-the-diff-before-describing-it
enforced_by: []
status: draft
sources:
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: docs/rules/writing.md
    locator: rule 10, the commit messages bullet
    origin: user
    backed_by: stated
    date: 2026-11-02
  - repo: davidshq/qb64rust
    commit: 4511b75e40a1
    path: docs/rules/git.md
    locator: rule 13, "A commit message body names the specific behaviors…"
    origin: user
    backed_by: incident
    date: 2026-11-09
---

## Rule

A commit message has a subject of about 50 characters that completes the sentence "If applied, this
commit will ...", and a body wrapped at 72 characters that says what changed and why. The body names the
specific behaviors, files or fixes that changed. It does not say "match the code" or "update specs".

## Why

The log is read by someone looking for when a behavior changed. A subject in that form reads as an
action, and a body with specifics can be found by searching.
