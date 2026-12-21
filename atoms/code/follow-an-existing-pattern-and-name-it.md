---
id: code/follow-an-existing-pattern-and-name-it
title: Follow an existing pattern, and name it
kind: rule
summary: Build new code in the shape of code the project already has, and name the file or class being followed; propose a new pattern only when none fits.
scope: universal
applies_to: []
tags: [consistency, design, style]
params: {}
requires: []
conflicts: []
related: [code/reuse-the-helper-that-exists]
enforced_by: []
status: draft
sources:
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: openspec/config.yaml
    locator: rules.design, first rule
    origin: unknown
    backed_by: stated
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: docs/ai_coding_styleguide.md
    locator: opening paragraph, "Each rule names a place in the code that already follows it"
    origin: user
    backed_by: stated
---

## Rule

Before introducing a structure, find where the project already solves a similar problem, and follow
that shape. In a design or a summary of the change, name the file or class you followed. Introduce a
new pattern only when none fits, and say why.

A project's style rules can do the same: each rule names a place in the code that already follows it,
so the reader has a model to copy.

## Why

Naming the model makes the choice checkable: the reviewer can open it and see whether the new code
really matches. A codebase where each change brings its own pattern ends up with one of everything.
