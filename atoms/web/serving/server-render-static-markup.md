---
number: 454
id: web/server-render-static-markup
title: Render static markup on the server
kind: rule
summary: In a server-rendered app, JavaScript owns behavior, state and truly dynamic repeated content; page and dialog markup is rendered by the server.
scope: stack
applies_to: [server-rendered-web]
tags: [javascript, templates, hotwire]
params: {}
requires: []
conflicts: []
related:
  - tooling/encode-a-house-convention-as-a-lint-rule
enforced_by:
  - tooling/lint-ratchet-with-a-per-file-baseline
status: draft
---

## Rule

- JavaScript owns behavior, state and content that is truly dynamic and repeated. Do not put a mostly
  static page's or dialog's HTML into template strings assigned to `innerHTML`.
- If a dynamic dialog needs a shell, render the shell in the server's templates and have the script
  fill its targets.
- Rows that the browser has to build clone a `<template>` element the server rendered. Mark each point
  the script fills in with a dedicated data attribute, never a styling class or another controller's
  hook.
- Prefer a server-rendered page and a reload to keeping client-side state in a controller.
- Repeated inline styles become a CSS class or one local variable.

## Why

Markup in JavaScript strings escapes the template system's escaping, its partials and its linting, and
splits one screen's markup across two languages. Keeping it on the server keeps one source for what the
page shows.

## Further reading

- [MDN: the template element](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/template): holding markup that a script uses later.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: AGENTS.md
  locator: Frontend, bullets two and three
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/ai_coding_styleguide.md
  locator: section 10 (server-rendered views first), first two bullets
  origin: user
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Stimulus conventions, bullets four and five
  origin: unknown
  backed_by: stated
```
