---
number: 441
id: web/no-underscore-folders-in-an-extension
title: No folder that starts with an underscore in an extension
kind: rule
summary: Chrome refuses to load an extension that holds a file or folder whose name starts with `_`, such as `__tests__`; only `_locales` is allowed.
scope: stack
applies_to: [browser-extension]
tags: [packaging, files]
params: {}
requires: []
conflicts: []
related:
  - tooling/build-outputs-go-in-one-folder
enforced_by: []
status: draft
---

## Rule

Keep files and folders whose names start with `_` out of the folder that Chrome loads. Name the test
folder `tests/`, not `__tests__/`, or load the extension from a build folder that holds only what
ships. `_locales` is the exception, because Chrome reserves it for translations.

## Why

Chrome reserves such names for itself and refuses the whole extension, although nothing refers to
the folder.

## Seen in practice

A project renamed its test folders after Chrome refused to load the extension because of
`__tests__`.

## Sources

```yaml
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: docs/architecture/CHROME_EXTENSION_TESTING_BEST_PRACTICES.md
  locator: 'Critical Issue: Directory Naming Restrictions'
  origin: unknown
  backed_by: incident
```
