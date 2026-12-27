---
number: 240
id: safety/private-notes-in-a-sibling-private-repo
title: Keep private project notes in a private repo beside the public one
kind: pattern
summary: Notes that need version control but must never be public go in a separate private repo, not in an ignored file or in history to be stripped later.
scope: universal
applies_to: []
tags: [open-source, git, operations]
params: {}
requires: []
conflicts: []
related:
  - safety/nothing-private-in-the-repo
  - docs/records-live-in-the-repo-they-describe
  - docs/append-only-histories-are-never-rewritten
enforced_by: []
status: draft
---

## Rule

When a project is public, or will be, keep notes that must not be public (deploy logs, incident
write-ups, infrastructure notes) in a private repo of their own beside it.

- Do not keep them in an ignored file in the public repo: nothing versions it or backs it up.
- Do not commit them to the main repo with a plan to strip them from the history before publishing.
- Say in one place in the main repo's documents that such notes are kept elsewhere, without copying
  what they say, and correct that pointer when the notes move.
- A private repo is not a store for secrets. Write down the names of secrets, never their values.

## Why

Such notes need two things that one repo cannot give: a history, and absence from the public
history. Stripping them later rewrites every commit after them, which breaks each recorded commit
hash and each link to a removed file.

## Seen in practice

A history rewrite left recorded deploy hashes pointing at commits that no longer existed.

## Further reading

- [GitHub Docs, removing sensitive
  data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository):
  the side effects of rewriting a history.

## Sources

```yaml
- repo: davidshq/tasks-ops
  commit: 7d5c3547dae0
  path: README.md
  locator: Why a separate repo instead of a gitignored file; Conventions
  origin: unknown
  backed_by: incident
  date: 2026-09-16
```
