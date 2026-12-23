---
id: code/delete-what-loses-its-last-caller
title: Delete what loses its last caller, in the same change
kind: rule
summary: When a change removes the last use of a module, service or event, delete it in that change, with its tests and any emitters or listeners left unpaired.
scope: universal
applies_to: []
tags: [dead-code, refactoring]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

When a change removes the last caller of a module, service or event, delete it in the same change:
the module itself, its tests, and any emitter with no listener or listener with no emitter that is
left behind. Do not leave unreachable code for later.

Before deciding that nothing calls it, also search for references by name: in strings, configuration,
templates, routes and dependency-injection registrations. Code that callers outside the repo may use,
such as a published package's exports or a public endpoint, is not dead just because the repo stops
calling it. Deprecate it instead, or ask.

## Why

Unreachable code keeps its tests passing and its name turning up in searches, so it looks alive. The
moment its last caller goes is the only moment someone knows for sure that it is dead.

## Notes

Added in review (2026-12-21), not in the source: the search for references by name, and the exception
for code that callers outside the repo may use.

## Further reading

- [Dead code](https://refactoring.guru/smells/dead-code): why unused code collects, and how to remove
  it.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: JavaScript, third bullet
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: Summary, item 43
  origin: unknown
  backed_by: incident
```
