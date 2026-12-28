---
number: 129
id: docs/never-hand-edit-generated-files
title: Change the source of a generated file, never the file
kind: rule
summary: Never edit a generated file by hand; change what it is generated from, run the generator, and have the file's header name both.
scope: universal
applies_to: []
tags: [generated-files, counts]
params: {}
requires: []
conflicts: []
related:
  - docs/describe-the-present
  - meta/generate-tool-copies
enforced_by: []
status: draft
---

## Rule

Never edit a generated file by hand, not even for a one-word fix. Change what it is generated from, or
the generator itself, and run the generator again. If you cannot run it, say so and leave the generated
file as it is.

Before editing a file, look at its first lines for a notice that it is generated. When you write a
generator, have it put that notice at the top of its output, naming the source and the command or tool
that generates it. If the format has no comments, say it in the project's docs instead.

The same holds for a generated part of a hand-written document. A count or figure that a tool can compute
(tests per suite, pass rates, coverage) is written there by that tool, between markers it owns, when it
runs. Never edit those numbers by hand, and do not add a "progress" paragraph that restates them.

## Why

The next run of the generator overwrites a hand edit without a warning, and until then the file and its
source disagree. A notice in the file itself reaches whoever opens it, including an agent that never read
the project's rules. A hand-written count is wrong the next time anything changes; one a tool writes is
wrong only if the tool has not run, and a check can tell when that is.

## Seen in practice

The source generates an index and its rendered rules files. Each one starts with a line that says not to
edit it, and the rendered rules also name the manifest they come from.

## Variants

Another source, a compiler that emits C, allows one exception: patching the output for a moment to
test an idea about the generator. The patch is then removed and the generator fixed.

## Notes

Merged in review (2026-12-22): `docs/generated-numbers-never-by-hand` was folded into this atom.

## Further reading

- [go generate](https://pkg.go.dev/cmd/go): Go's fixed notice, `Code generated ... DO NOT EDIT.`, which
  tools can recognize.
- [Customizing how changed files appear](https://docs.github.com/en/repositories/working-with-files/managing-files/customizing-how-changed-files-appear-on-github):
  `linguist-generated` hides generated files in GitHub's diffs.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/dart/coding-style.md#L158), in a Dart style guide: "Never manually edit generated files"
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/TODOS.md#L1330): "never hand-edit generated files."
- [JuliusBrussee/caveman](../../research/128438--JuliusBrussee--caveman--2026-12-23.md): "Edit sources, never mirrors"
- [unclebob/swarm-forge](../../research/4134--unclebob--swarm-forge--2026-12-23.md): "Generated manifests are not edited"
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/AGENTS.md#L48) (part): "run `go generate ./internal/llm` from the"
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/docs/adr/3524-cjs-sdk-hard-seam.md#L75) (part): "A top-of-file banner is auto-inserted by each generator"
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/skill/reference/live.md#L209) (part): "points to a generator template"
- [thedaviddias/Front-End-Checklist](../../research/75072--thedaviddias--Front-End-Checklist--2026-12-23.md) (part): "Generated skills with one source"

## Sources

```yaml
- repo: davidshq/atomic-rules
  commit: 5eb606a7e1cf
  path: AGENTS.md
  locator: the layout block and the bullet on adopting atoms
  origin: unknown
  backed_by: stated
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: openspec/config.yaml
  locator: rules.tasks, second entry
  origin: unknown
  backed_by: stated
  date: 2026-10-16
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/dos-and-donts-standards.mdc
  locator: Do, regenerate generated types
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: .cursor/rules/qb64fresh-codegen.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: docs/adrs/ADR-0017-generated-code-is-ephemeral.md
  locator: Rule
  origin: unknown
  backed_by: stated
```
