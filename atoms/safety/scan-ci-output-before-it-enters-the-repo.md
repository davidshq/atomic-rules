---
number: 244
id: safety/scan-ci-output-before-it-enters-the-repo
title: Scan files from CI before they enter the repo
kind: guard
summary: Before applying files a CI run produced, refuse any that hold the runner's paths, host name or account; apply without staging.
scope: universal
applies_to: []
tags: [privacy, ci, artifacts]
params: {}
requires: []
conflicts: []
related:
  - safety/nothing-private-in-the-repo
  - git/user-owns-the-index
enforced_by: []
status: draft
---

## Check

When a CI run produces files meant for the repo (updated fixtures, counts, a patch), a local script
fetches them and:

- refuses if the run is unfinished, or is of another commit than the checkout's;
- refuses if the files hold the runner's home folder, host name or account name;
- applies the rest with a plain `git apply` after `git apply --check`, so nothing is staged.

## Why

A runner's output carries the runner's identity the same way a workstation's carries the user's.
Applying without staging keeps the user's review of what goes into the commit.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: tools/check/fetch_merge.py
  locator: module docstring, apply_patch
  origin: unknown
  backed_by: stated
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: .github/workflows/macos-suites.yml
  locator: header comment
  origin: unknown
  backed_by: stated
```
