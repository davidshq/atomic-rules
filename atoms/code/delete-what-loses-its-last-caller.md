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
sources:
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: AGENTS.md
    locator: JavaScript, third bullet
    origin: unknown
    backed_by: stated
---

## Rule

When a change removes the last caller of a module, service or event, delete it in the same change:
the module itself, its tests, and any emitter with no listener or listener with no emitter that is
left behind. Do not leave unreachable code for later.

## Why

Unreachable code keeps its tests passing and its name turning up in searches, so it looks alive. The
moment its last caller goes is the only moment someone knows for sure that it is dead.
