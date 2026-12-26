---
number: 91
id: code/the-core-does-not-know-its-extensions
title: The core does not know its extensions
kind: rule
summary: Optional features plug into slots the core offers; core code never names one, stores its fields or checks whether it is on.
scope: universal
applies_to: []
tags: [plugins, architecture, boundaries, open-closed, dependency-inversion]
params: {}
requires: []
conflicts: []
related:
  - code/package-by-feature
  - code/a-missing-record-is-not-a-delete
  - web/never-trust-the-client
  - workflow/weigh-build-refuse-wait-and-reuse-equally
enforced_by: []
status: draft
---

## Rule

In a program with optional extensions, plugins or add-ons:

- Dependencies point one way. An extension may call the core; the core never imports an extension,
  reads its tables, or has a branch for one of them.
- When a core screen has to show an extension's items, the core offers a slot and the extension
  fills it. The core stores at most the extension's id and an item id that it cannot interpret; the
  extension supplies the label, the link and the permission check.
- An item that cannot be resolved, because its extension is off or the user may not see it, is
  hidden and not deleted. Turning the extension on again brings it back. The extension itself
  removes references when its own item is deleted.
- Whether an extension is on is checked where the data is, on the server, with an error code of its
  own. Callers match the code, never the text of the message.
- Handle every state: off, on, and on but hidden by the user. When it is off, show nothing in its
  place.

## Why

Each "if this extension is on" in the core is a dependency in the wrong direction. After a few of
them, no extension can be changed or removed without touching the core, and every user pays for
features they do not have.

## Seen in practice

A task manager needed starred items from an optional whiteboard in its main navigation. The
navigation table got three generic columns, and the whiteboard registers a function that resolves
them, so the next extension needed no change to the core.

## Notes

The source also refuses to move a feature that has shipped as core behind a switch: users have it
already, and checks on the busiest tables are expensive.

## Further reading

- [Contribution points](https://code.visualstudio.com/api/references/contribution-points): an example; an
  extension declares what it adds, and the editor offers the slots.

## In other rule sets

- [palkan/layered-rails-skills](../../../research/488--palkan--layered-rails-skills--2026-12-23.md)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/skills/extensions/SKILL.md
  locator: The two rules everything else follows; Putting extension items into a core surface
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/adr/0030-extensions-capability-gate.md
  locator: Decision; Absence from the catalog is what makes something core
  origin: unknown
  backed_by: stated
```
