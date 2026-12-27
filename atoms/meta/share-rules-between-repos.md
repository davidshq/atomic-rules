---
number: 177
id: meta/share-rules-between-repos
title: Share rules between repos from one source
kind: pattern
summary: Keep rules common to several repos in one repo and link them into the others from a manifest, or render copies where links would break, as in CI.
scope: universal
applies_to: []
tags: [multi-repo, structure, drift]
params:
  rules_repo: the repo that holds the shared rules
requires: []
conflicts: []
related:
  - meta/one-skills-folder-for-every-tool
  - meta/state-each-rule-once
  - meta/one-rules-file-imported-per-tool
enforced_by: []
status: draft
---

## Rule

When several repos need the same rules, keep one copy in a repo of its own, `{{rules_repo}}`,
checked out beside the others, and link the rules from there into each repo. Such links are broken for
anyone who clones only one repo, for CI, and on Windows without symlinks turned on. Where that matters,
render copies that carry the source's version, and render again to update.

- Each consuming repo has a manifest that lists the shared files it wants, and a sync script that
  links them into its rules folder. Git hooks run the script after a checkout and a merge.
- The script never replaces a real file with a link unless told to. When the rules repo is not
  there, it says so and exits without an error, so that a lone clone still works.
- File names show where the truth lives: `<topic>-standards` is shared and never edited in a
  consuming repo; `<topic>-local-standards` belongs to that repo.
- The shared file holds what is portable. The local file holds only this repo's paths, commands and
  exceptions, and points to the shared one.

## Why

Copied rules drift: a correction made in one repo never reaches the others. A link has one text to
correct. The naming tells an agent, before it edits, whether the change will affect every repo or
only this one.

## Seen in practice

One of the sources could not link a shared skill. Its commit hook uses a tool that stashes changes,
and git refuses paths beyond a symbolic link that leaves the repo. It keeps a real copy instead, and
the file says so and names the original.

## Notes

This library's `adopt-atoms` skill renders such copies.

Corrected in review (2026-12-27): where links break moved from these notes to the rule.

## Further reading

- [Memory](https://code.claude.com/docs/en/memory): Claude Code does not load rules linked from outside
  the working folder until the user approves it.

## In other rule sets

- [steipete/agent-scripts](../../research/7740--steipete--agent-scripts--2026-12-23.md)

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: scripts/sync-mac-ai-cursor-rules.sh
  locator: header and sync_one
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .husky/post-checkout
  locator: whole file
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/README.md
  locator: Naming conventions (shared vs repo-local); Consuming repos
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-curate
  commit: fad532efef24
  path: .cursor/rules/project-local-standards.mdc
  locator: Shared Cursor rules (symlinks)
  origin: unknown
  backed_by: stated
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: AGENTS.md
  locator: Rules, Sync shared rules
  origin: unknown
  backed_by: stated
```
