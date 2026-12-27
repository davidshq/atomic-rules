---
number: 359
id: tooling/build-outputs-go-in-one-folder
title: Build outputs go in one folder
kind: rule
summary: When the project compiles to a program, write it only to the output folder, with an explicit output option, never to the repo root.
scope: universal
applies_to: []
tags: [builds, gitignore]
params:
  output_folder: where build outputs go
requires: []
conflicts: []
related:
  - workflow/check-which-build-is-running-before-diagnosing
  - tooling/long-running-builds-get-their-own-build-folder
enforced_by: []
status: draft
---

## Rule

When the project compiles to a program, the program goes in `{{output_folder}}`, never in the repo
root. Pass the output path explicitly, because the compiler's default is often the current folder.
Create the folder if it is missing, and use the same path in documentation and in commands you give
the user.

## Why

A binary in the repo root is easily committed by accident, and a second copy elsewhere means that
the one being run may not be the one just built.

## Sources

```yaml
- repo: davidshq/find-uncommitted
  commit: 951e02d57594
  path: .cursor/rules/binaries-output.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
```
