---
id: safety/nothing-private-in-the-repo
title: Nothing private, personal or secret goes into the repo
kind: rule
summary: No full local paths, machine names, network shares, tokens or passwords in committed files, recorded outputs or commit messages; use placeholders.
scope: universal
applies_to: []
tags: [privacy, secrets, fixtures]
params:
  allowed_identity: what is public anyway and may appear
requires: []
conflicts: []
related:
  - safety/scan-release-artifacts-before-publishing
enforced_by:
  - safety/scan-tracked-files-for-private-paths
  - safety/mask-local-paths-when-recording-output
  - safety/scan-ci-output-before-it-enters-the-repo
status: draft
---

## Rule

Nothing private, personal or secret goes into the repo. No full local paths (a home folder, a temp
folder), machine or host names, network shares, tokens, keys or passwords. This covers committed
files, recorded fixtures and tool outputs, and commit messages.

Use repo-relative paths. When recording a tool's output, replace a local path with a placeholder such
as `<FIXTURES>`. Check new files and recorded outputs before handing them over to be staged.

What is public anyway is fine: {{allowed_identity}}.

## Why

Recorded outputs are where this goes wrong: a compiler's error message or a test log carries the full
path of the machine it ran on, and nobody reads fixtures line by line. Once pushed, it stays in the
history.

## Variants

The source allows the user's name, email address and GitHub usernames, as they appear in commit
authorship and repo references.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: Explicit Human Rules, rule 2
  origin: user
  backed_by: stated
```
