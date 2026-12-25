---
id: web/store-formatted-text-as-source-not-html
title: Store formatted text as its source, not as HTML
kind: rule
summary: When users can format text, save it as Markdown, never HTML; have the server reject what is outside the allowed subset, and render it without raw HTML.
scope: repo
applies_to: [web]
tags: [security, xss, markdown]
params: {}
requires: []
conflicts: []
related:
  - web/never-put-untrusted-text-into-html
  - code/validate-data-where-it-enters
enforced_by: []
status: draft
---

## Rule

- Store what users format as Markdown source. Do not store HTML.
- Define the allowed subset, and have the server reject anything outside it on every write. A check
  in the client is only for a quicker message.
- Render it with a component that turns the source into elements and has raw HTML switched off.
- Allow only `http` and `https` addresses in links and images.

## Why

With no HTML in storage and none injected on display, there is nothing to sanitize and no sanitizer
to keep up to date. Every other client of the same data starts from the same safe text.

## Notes

Changed in review (2026-12-24): the scope is now `repo`, because storing Markdown is a design decision of
the source repo.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: docs/security-input-xss.md
  locator: Summary; Allowed task Markdown (description + comment body)
  origin: unknown
  backed_by: stated
```
