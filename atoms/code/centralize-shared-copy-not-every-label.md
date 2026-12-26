---
number: 28
id: code/centralize-shared-copy-not-every-label
title: Centralize shared copy, not every label
kind: rule
summary: Put user-facing text in a shared module only when it must match across surfaces, cross client and server, or teach product vocabulary; keep one-offs inline.
scope: universal
applies_to: []
tags: [copy, ui, consistency]
params:
  user_guide: where long, explanatory help text lives, such as the user guide or help center
requires: []
conflicts: []
related:
  - code/one-word-per-concept
  - code/single-source-for-shared-values
  - code/no-translation-catalog-before-a-second-language
enforced_by: []
status: draft
---

## Rule

- Centralize a user-facing string when it must stay the same across several surfaces, when client and
  server both show it (notifications, email), or when it teaches product vocabulary users confuse.
- Keep single-use labels and errors tied to one flow inline in their component. Do not sweep every label
  into one file.
- Group shared copy by feature area, and split a shared file when it grows past a dozen or so entries.
- Long explanations belong in {{user_guide}}; code keeps one scannable line.

## Why

Hints that explain the same concept, written separately in each component, drift apart and teach users
contradictory vocabulary. A single file holding every label is the opposite failure: nobody can find
anything in it, and nothing in it needed to be shared.

## Further reading

- [Message declaration](https://formatjs.github.io/docs/getting-started/message-declaration/): advises
  text next to its use in translated apps as well, with a tool that collects it.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/copy-centralization.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
  date: 2026-08-26
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/agent-rules-ledger.md
  locator: copy-centralization entry
  origin: unknown
  backed_by: stated
```
