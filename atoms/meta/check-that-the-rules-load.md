---
number: 161
id: meta/check-that-the-rules-load
title: Check that the rules still load after changing them
kind: rule
summary: After changing rules files, their imports or skill links, check that the agent tool really loads each one; a broken import fails without an error.
scope: universal
applies_to: []
tags: [imports, skills, verification]
params: {}
requires: []
conflicts: []
related:
  - meta/topic-files-imported-by-the-root
  - meta/one-rules-file-imported-per-tool
  - meta/one-skills-folder-for-every-tool
enforced_by: []
status: draft
---

## Rule

After you add, move or rename a rules file or a skill, or change an import or a link that leads to one,
check that the agent tool still loads all of them. Use the project's own check if it has one. Otherwise
start a new session and compare what the tool lists as loaded with what should be there.

That the files exist is not enough: an import can be too deep, or sit in a code span where the tool
ignores it. The session that made the change does not count either, because it loaded the rules before
the change. If you cannot check a tool that the project uses, say which one.

## Why

A tool that cannot follow an import or a link usually says nothing. The agent then works without the
rule, and nobody finds out until the rule is broken.

## Seen in practice

The source has a script that follows the imports from the root file, then starts a throwaway session and
compares what it loaded with what the manifest lists. A hook runs it when a session starts.

## Further reading

- [Memory](https://code.claude.com/docs/en/memory): Claude Code follows imports to a depth of four and
  ignores one inside a code span.

## Sources

```yaml
- repo: local
  commit: none
  path: AGENTS.md
  locator: the bullet on changes to CLAUDE.md, AGENTS.md or .agents/
  origin: unknown
  backed_by: stated
```
