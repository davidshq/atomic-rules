---
id: safety/a-pre-push-hook-scans-for-secrets
title: A pre-push hook scans for secrets
kind: guard
summary: A versioned pre-push hook scans the commits being pushed for secrets, refuses the push if it finds one, and refuses it too if the scanner is missing.
scope: universal
applies_to: []
tags: [secrets, git, hooks]
params: {}
requires: []
conflicts: []
related:
  - safety/no-secrets-get-committed
  - safety/scan-the-diff-for-secrets-before-committing
  - tooling/versioned-pre-commit-hook-installed-by-setup
  - testing/prove-a-new-check-can-fail
  - meta/guard-messages-say-what-to-do-instead
enforced_by: []
status: draft
---

## Check

A git `pre-push` hook, kept in the repo, runs a secret scanner (`gitleaks`, for example) over the
commits being pushed, and refuses the push if it finds something.

- It scans only the new commits. For a branch that the remote does not have yet, it scans everything
  reachable from it.
- It fails closed: if the scanner is not installed, the push is refused, and the message says how to
  install it.
- The one way around it is an environment variable set for that push, and the hook prints that the
  scan was skipped.
- The scanner redacts what it finds, so that the secret does not end up in a log as well.
- Setup points `core.hooksPath` at the versioned folder, because git does not turn such hooks on by
  itself.

Test the hook by pushing a throwaway branch to a local bare repo with a made-up token in it.
Scanners ignore the well-known example keys from documentation, so a test with one of those passes
and proves nothing.

## Why

A secret that has reached a remote stays in its history. Deleting the file does not help: the
credential must be replaced and the history rewritten. The push is the last moment when the repair
is cheap. That nothing in the repo is supposed to be a secret is an expectation, not a check.

## Notes

The source chose push over commit because a tool commits there on the user's behalf, and a failing
pre-commit hook would stop that tool halfway with files left staged. Where people make the commits,
a pre-commit scan finds the secret earlier, and the two can be combined.

## Sources

```yaml
- repo: davidshq/ruledex-store
  commit: 0b354060d794
  path: hooks/pre-push
  locator: whole file
  origin: unknown
  backed_by: stated
  date: 2026-08-09
- repo: davidshq/ruledex-store
  commit: 0b354060d794
  path: hooks/README.md
  locator: whole file
  origin: unknown
  backed_by: stated
  date: 2026-08-09
```
