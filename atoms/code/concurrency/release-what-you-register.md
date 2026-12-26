---
number: 77
id: code/release-what-you-register
title: Release what you register
kind: rule
summary: Everything a component registers (listener, timer, connection) is released when it is unloaded, through the host's own registration helper if it has one.
scope: universal
applies_to: []
tags: [lifecycle, memory]
params: {}
requires: []
conflicts: []
related:
  - web/cancel-the-request-that-was-overtaken
enforced_by: []
status: draft
---

## Rule

When you add a listener, a timer, a watcher or a connection, add its release in the same edit. If
the host offers a helper that releases things on unload (`registerEvent`, `registerInterval`, the
return value of an effect), always use it rather than the plain call.

## Why

What is left behind goes on running after the component is gone. After a reload there are two of it,
each event is handled twice, and memory use grows.

## Further reading

- [Synchronizing with effects](https://react.dev/learn/synchronizing-with-effects): the same rule in
  React; an effect returns the function that undoes it.

## In other rule sets

- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/memory-leaks/SKILL.md#L27)
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/arkts.md#L18) (part)

## Sources

```yaml
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: docs/DEVELOPMENT.md
  locator: Event Registration Best Practices; Interval Registration
  origin: unknown
  backed_by: stated
```
