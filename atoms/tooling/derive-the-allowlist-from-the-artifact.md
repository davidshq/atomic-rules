---
id: tooling/derive-the-allowlist-from-the-artifact
title: Derive the allowlist from the artifact it governs
kind: guard
summary: Generate a lint allowlist from what ships (the CSS classes that exist) instead of a hand list; test the extractor both ways, as over-collecting is silent.
scope: universal
applies_to: []
tags: [lint, css, allowlists]
params: {}
requires: []
conflicts: []
related:
  - tooling/gate-on-an-allowlist-of-expected-findings
  - meta/gate-invariants-keep-judgment-in-prose
  - tooling/encode-a-house-convention-as-a-lint-rule
enforced_by: []
status: draft
sources:
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: app/eslint-semantic-classes.mjs
    locator: header comment
    origin: unknown
    backed_by: incident
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: scripts/verify-semantic-class-whitelist.mjs
    locator: header comment and fixture check
    origin: unknown
    backed_by: stated
  - repo: davidshq/tasks-api
    commit: e0bd83ff0bc8
    path: docs/adr/0037-generated-semantic-class-allowlist.md
    locator: Decision
    origin: unknown
    backed_by: stated
---

## Check

- When lint allows only names that exist somewhere (class names that have CSS, ids that have a handler),
  build the allowlist from that place at lint time rather than keeping a list by hand. Adding the thing
  allows the name; deleting it makes every remaining use an error at its call site.
- No escape hatch: nothing can be allowed into existence.
- Test the extractor in both directions with a fixture. Collecting too little fails loudly (lint rejects
  a real name); collecting too much, such as a token scraped from a comment, silently allows a name with
  nothing behind it, which is the failure the gate exists to stop.

## Why

A hand-kept list cannot tell a name that exists from one that used to, or from a typo inside a wildcard.

## Seen in practice

A hand-kept list had 133 entries, 56 of them wildcard families like `app-.*`. A typo inside a
family, or a class whose CSS had been deleted, passed lint.
