---
number: 369
id: tooling/long-running-builds-get-their-own-build-folder
title: A program left running comes from a build folder of its own
kind: rule
summary: A session that leaves a build of the project running in the background builds it into a separate folder, never the shared debug or release folder.
scope: stack
applies_to: [windows]
tags: [build-folder, background-processes]
params:
  own_build_dir: how to build into a separate folder
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

When you leave a build of this project running in the background (a server, a language server, a
watcher), build it into a folder of its own, {{own_build_dir}}, or run a copy. Never leave it running
from the shared build folder.

## Why

Windows does not let a build replace an executable that is running. Every other session's build, and
the project's checks, then fail with "Access is denied" on that file.

## Seen in practice

A dev server left running from the shared debug folder made two runs of the project's quick
checks fail.

## Variants

The source sets `CARGO_TARGET_DIR=target/claude-<name>`, and a cleanup tool removes such a folder two
days after it was last written unless a program in it still runs.

## Further reading

- [Cargo environment variables](https://doc.rust-lang.org/cargo/reference/environment-variables.html):
  `CARGO_TARGET_DIR` sets where all generated artifacts go.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/testing.md
  locator: '"A program left running comes from a build folder of its own"'
  origin: user
  backed_by: incident
  date: 2026-11-29
```
