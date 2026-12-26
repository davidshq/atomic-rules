---
number: 49
id: code/keep-a-misleading-public-name-and-document-it
title: Keep a misleading public name, and document it
kind: rule
summary: Do not rename a field or function that others already use because the name is poor; say in its documentation what it really means.
scope: personal
applies_to: []
tags: [api, compatibility]
params: {}
requires: []
conflicts: []
related:
  - code/one-word-per-concept
  - docs/keep-a-not-doing-list
  - workflow/preserve-behavior-unless-authorized
enforced_by: []
status: draft
---

## Rule

In a package that others depend on, a poor name is not a reason for a breaking change. Keep the
name, state in its documentation comment what it holds and what it does not, and record the decision
so that it is not proposed again.

## Why

A rename breaks every user and gives them nothing but a nicer word.

## Seen in practice

A field named `reviews` holds the number of ratings, not of reviews. It stayed, with a comment.

## Notes

`personal`, because it weighs users against clarity. A project with few users, or one about to
release a major version, may decide to rename.

## Further reading

- [AIP-180](https://google.aip.dev/180): Google's rules for its APIs; removing or renaming a field is a
  breaking change.

## Sources

```yaml
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: docs/DEV-DECISIONS.md
  locator: 'v3.0.0: Changes we decided not to make; Don’t rename `App.reviews` to `App.ratingsCount`'
  origin: unknown
  backed_by: stated
```
