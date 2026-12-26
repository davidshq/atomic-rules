---
number: 381
id: tooling/raise-the-version-with-every-plugin-change
title: Raise the version with every plugin change
kind: rule
summary: Any change to a plugin's commands, hooks or skills raises its version in the same change, because the host caches plugins by version.
scope: stack
applies_to: [agent-plugins]
tags: [release, caching]
params: {}
requires: []
conflicts: []
related:
  - workflow/suggest-a-version-bump-but-ask
  - tooling/stamp-each-build
enforced_by: []
status: draft
---

## Rule

When you change anything of an agent plugin that users receive (a command, a hook, a skill, a
manifest), raise the plugin's version in the same change, in every file that holds it.

## Why

The host stores a plugin under its version and updates only when that differs. With the version
unchanged, users keep the old files, and the fix appears not to work.

## Further reading

- [Versions and updates](https://code.claude.com/docs/en/plugins/loading): a version set in the manifest
  keeps every user on the cached copy until it changes, however many commits are pushed.

## Sources

```yaml
- repo: davidshq/chronicle
  commit: 454d9554bbd1
  path: docs/DEVELOPMENT.md
  locator: Note, "Claude Code caches plugins by version"
  origin: unknown
  backed_by: stated
```
