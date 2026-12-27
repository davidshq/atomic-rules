---
number: 397
id: tooling/update-through-the-tools-own-mechanism
title: Update through the tool's own mechanism
kind: rule
summary: Upgrade a framework or generator with the update command it provides, not by copying files or editing versions by hand; go by hand only when it has none.
scope: universal
applies_to: []
tags: [upgrades, dependencies]
params: {}
requires: []
conflicts: []
related:
  - docs/never-hand-edit-generated-files
  - tooling/use-the-projects-package-manager
enforced_by: []
status: draft
---

## Rule

When a framework, site generator or template has its own way to update (an update command, a sync, a
migration script), use that. Do not copy new files in or edit versions by hand. If the built-in way
fails or does not cover the case, say so before doing it by hand.

## Why

The built-in update also runs migrations and keeps local changes apart from the tool's own files. A
manual update skips those steps, and the next built-in one then starts from a state it does not
expect.

## Further reading

- [Upgrading Ruby on Rails](https://guides.rubyonrails.org/upgrading_ruby_on_rails.html): `app:update`
  creates and changes files in an interactive session.

## Sources

```yaml
- repo: davidshq/garden
  commit: 1aa574318178
  path: content/AGENTS.md
  locator: first bullet
  origin: unknown
  backed_by: stated
```
