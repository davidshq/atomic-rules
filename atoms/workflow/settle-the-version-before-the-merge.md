---
number: 489
id: workflow/settle-the-version-before-the-merge
title: Settle the version before the merge starts
kind: rule
summary: At the start of a merge into the main branch, ask which version it brings, then set that version everywhere at once.
scope: universal
applies_to: []
tags: [release, versioning]
params:
  version_files: every file that states the version
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

First, before anything else in a merge into the main branch, ask the user which version it brings.
Show what the branch holds since the last tag, and give a recommendation. "No new version" is one of
the answers.

Then, without being asked again, set the version in {{version_files}}, turn the changelog's
"Unreleased" heading into the version, and search the documents for text that names the coming
version ("next release") and fix it.

## Why

A version is stated in several files. When the bump is a late step of the plan, one of them is missed,
and the release ships with two versions in it.

## Seen in practice

A merge left one package manifest at the previous version, because the plan put the change at a later
step and the agent waited for it.

## Further reading

- [Keep a Changelog](https://keepachangelog.com/en/1.1.0/): collects changes under "Unreleased" until a
  version takes them.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: .claude/skills/release/SKILL.md
  locator: section 1
  origin: user
  backed_by: incident
  date: 2026-11-30
```
