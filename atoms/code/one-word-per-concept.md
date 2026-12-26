---
number: 64
id: code/one-word-per-concept
title: 'Ubiquitous language: one word per concept, across code, UI and docs'
kind: rule
summary: Before naming something new, check what the rest of the app calls the same idea, and use that word in code, interface and documentation alike.
scope: universal
applies_to: []
tags: [naming, consistency, ddd]
params: {}
requires: []
conflicts: []
related:
  - code/follow-an-existing-pattern-and-name-it
enforced_by: []
status: draft
---

## Rule

Before naming a new method, field, screen or concept, check what other parts of the app call the same
idea, and use that word. Use the same word in the code, the user interface and the documentation.
Follow the app's naming shapes too: if the existing lookups are named `find_<thing>_by_<key>`, a new
one is as well.

## Why

Two words for one thing make readers wonder whether they are two things, and make searching unreliable.
An agent naming in isolation picks a reasonable word that happens to differ from the one already in use.

## Further reading

- [Ubiquitous language](https://martinfowler.com/bliki/UbiquitousLanguage.html): one shared language
  for developers and users, used in the code as well.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: 6. Name things the way the rest of the app does
  origin: user
  backed_by: stated
```
