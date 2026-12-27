---
number: 247
id: safety/scan-tracked-files-for-private-paths
title: Scan tracked files for private paths
kind: guard
summary: A script that flags local paths, home folders, temp folders and network shares in tracked files; run it on every change.
scope: universal
applies_to: []
tags: [privacy, ci]
params: {}
requires: []
conflicts: []
related:
  - safety/nothing-private-in-the-repo
enforced_by: []
status: draft
---

## Check

A script walks every tracked file (and, with a flag, new untracked files that git does not ignore) and
reports each line that holds:

- a drive path (`C:\Users\...`, `D:\work\...`) or its POSIX form (`/c/Users/...`);
- a home folder (`/home/<name>/`, `/Users/<name>/`);
- a temp folder (`AppData\Local\Temp`);
- a network share (`\\host\share`).

It exits 1 on any finding. A line that must show such a path (the rule's own example, a test of
path handling, a made-up path in a third-party test) is allowed by an entry that names **both the file
and the text**, each with a comment saying why it is not private.

## Why

The written rule depends on someone reading every recorded output and fixture, which nobody does. A
scan finds the path the day it is added.

## Notes

In the source, the script runs only when someone starts it: its CI workflow is started by hand
(`workflow_dispatch`), and the project's quick checks do not call it. For an adopter, running it on
every change (a quick-check step, a pre-commit hook or a CI job on push) is what makes it a guard.

Host names cannot be recognized by pattern; the script says to check them by eye. Allowing by file and
text, never by file alone, keeps one allowed example from hiding a real path added later in the same
file.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: tools/repo_check/check_repo.py
  locator: PATH_PATTERNS, ALLOWED
  origin: unknown
  backed_by: stated
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: .github/workflows/repo-check.yml
  locator: whole file
  origin: unknown
  backed_by: stated
```
