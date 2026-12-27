---
number: 215
id: review/review-the-repo-in-session-not-the-open-file
title: '"Review changes" means the repo the session is working in'
kind: rule
summary: A review request refers to the repo the conversation has been working in, not the one whose file the editor happens to show; when in doubt, ask.
scope: universal
applies_to: []
tags: [editor-context]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

"Review changes" and the like mean the changes of the repo this session has been working in. A file
the editor shows as open or selected is attached by the editor on its own, and does not say which repo
to review. When in doubt, ask.

The same goes for a review command that is stored in one repo and used while the work is in another:
apply it to the repo that changed, with that repo's lint, tests, changelog and docs.

## Why

Editor context arrives looking like part of the user's message, but the user did not choose it.

## Seen in practice

After a session of work on one repo, the agent reviewed the staged changes of another, because a file
of that other repo was open in the editor.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: AGENTS.md
  locator: working rule 23
  origin: user
  backed_by: incident
  date: 2026-12-12
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: AGENTS.md
  locator: Learned User Preferences
  origin: user
  backed_by: stated
```
