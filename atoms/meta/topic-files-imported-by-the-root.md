---
number: 181
id: meta/topic-files-imported-by-the-root
title: Topic files imported by the root rules file
kind: pattern
summary: Move a long topic out of the root rules file into its own file, leaving a one-line pointer and an import; tell tools that cannot import to read each file.
scope: universal
applies_to: []
tags: [structure, imports]
params: {}
requires: []
conflicts: []
related:
  - meta/one-rules-file-imported-per-tool
enforced_by: []
status: draft
---

## Rule

When a topic's rules grow long (testing, writing style, git, documents), move them to a file of their
own under one rules folder, and leave in the root file the rule's number, its title in bold, and the
import line:

```
6. **Testing**: in `docs/rules/testing.md`, imported here:

@docs/rules/testing.md
```

State in the root file that an imported file's rules hold as much as its own, and that an agent whose
tool does not follow imports must open and read each of those files before it starts.

## Why

The root file stays short enough to read whole, and each topic can be edited and reviewed alone. The
pointer that stays behind keeps the numbering stable and shows a reader what exists without opening
every file. The sentence for other agents matters because an import is silently ignored by a tool that
does not know the syntax.

## Notes

Added in review (2026-12-23), not in the source: an import makes the files easier to edit, not the
context smaller. Claude Code loads imported files in full at the start, to a depth of four. A topic
needed only for some files belongs in a rule scoped to their paths, or in a skill.

## Further reading

- [Memory](https://code.claude.com/docs/en/memory): how imports, path-scoped rules and file size work in
  Claude Code.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: opening paragraphs and the @docs/rules imports
  origin: unknown
  backed_by: stated
```
