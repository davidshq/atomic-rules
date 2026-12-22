---
id: docs/never-hand-edit-generated-files
title: Change the source of a generated file, never the file
kind: rule
summary: Never edit a generated file by hand; change what it is generated from, run the generator, and have the file's header name both.
scope: universal
applies_to: []
tags: [generated-files]
params: {}
requires: []
conflicts: []
related: [docs/generated-numbers-never-by-hand, meta/generate-tool-copies-from-one-canonical-tree]
enforced_by: []
status: draft
sources:
  - repo: davidshq/atomic-rules
    commit: 5eb606a7e1cf
    path: AGENTS.md
    locator: the layout block and the bullet on adopting atoms
    origin: unknown
    backed_by: stated
---

## Rule

Never edit a generated file by hand, not even for a one-word fix. Change what it is generated from, or
the generator itself, and run the generator again. If you cannot run it, say so and leave the generated
file as it is.

Before editing a file, look at its first lines for a notice that it is generated. When you write a
generator, have it put that notice at the top of its output, naming the source and the command or tool
that generates it. If the format has no comments, say it in the project's docs instead.

## Why

The next run of the generator overwrites a hand edit without a warning, and until then the file and its
source disagree. A notice in the file itself reaches whoever opens it, including an agent that never read
the project's rules.

## Seen in practice

The source generates an index and its rendered rules files. Each one starts with a line that says not to
edit it, and the rendered rules also name the manifest they come from.
