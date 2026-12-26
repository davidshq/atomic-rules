---
number: 252
id: sourcing/check-outside-facts-in-their-source
title: Check outside facts that a recommendation rests on
kind: rule
summary: A claim about another language, library, tool or standard that is given as a reason is checked in its documentation or source, with the source named.
scope: universal
applies_to: []
tags: [verification, citations]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

Check outside facts that a recommendation rests on; do not rely on memory alone.

- This covers claims about other languages, libraries, tools, standards and their history, when they
  are given as reasons or comparisons: what an attribute is called, when a feature was adopted, what a
  standard library does.
- Check them in the official documentation, the source, or a proposal or release note. Name the source
  beside the claim.
- Not every passing remark needs a source. A well-known basic fact that no recommendation depends on
  may stand. When in doubt, check.
- A claim that could not be checked is marked as unchecked, and the reply says why.

The same holds before you suggest configuration, setup steps, an API call or a version number for an
outside system: open its current official documentation first.

This covers other products' interfaces too. When the user names a reference app, open its screenshot and
measure it (tones, separators, spacing); never describe it from memory.

## Why

Recalled details of this kind are often nearly right: a renamed attribute, a feature that was proposed
but not adopted. A design choice built on one inherits the error.

## Seen in practice

A comparison of two languages' reflection and macro facilities named libraries, attributes and a
standards vote from memory, with only a note that they were unchecked.

A claim about how a chat app separates its panels was wrong, with the app's screenshot already on the
page.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/sources.md
  locator: rule 17
  origin: user
  backed_by: incident
  date: 2026-11-16
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/design-system.mdc
  locator: reference app sentence
  origin: user
  backed_by: incident
  date: 2026-11-02
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/ai-standards.mdc
  locator: Documentation and System-Specific Recommendations
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: CLAUDE.md
  locator: Before You Start, External docs
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: CLAUDE.md
  locator: Lessons Learned, "When recommending tools"
  origin: unknown
  backed_by: stated
```
