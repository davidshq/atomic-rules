---
id: git/read-the-diff-before-describing-it
title: Read the diff before describing it
kind: rule
summary: Write a commit message or a review from the diff's content, never from file names, a diffstat or recent commit titles.
scope: universal
applies_to: []
tags:
- commit-messages
- review
requires:
- git/check-the-index-each-turn
conflicts: []
related:
- writing/commit-messages-say-what-and-why
enforced_by: []
params: {}
status: draft
sources:
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/git.md
  locator: rule 13, "--stat is not the change"
  origin: user
  backed_by: incident
  date: '2026-11-09'
---

## Rule

Before writing a commit message or reviewing staged changes, read the diff itself: `git diff --cached`,
in pieces if it is long. A diffstat lists files and line counts only. If the diff is too long to read
in full, say which parts you read and which you did not.

## Why

A message written from file names says "update specs". The diff says which behaviors changed, and that
is what a reader of the log needs.

## Seen in practice

A message for eight staged spec files was written from the diffstat alone and came out vague. The diff
held a list of specific measured behaviors.
