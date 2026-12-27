---
number: 363
id: tooling/encode-a-house-convention-as-a-lint-rule
title: Encode a house convention as a lint rule
kind: rule
summary: A convention checkable from the syntax tree becomes a small custom lint rule whose message names the right way; the docs say which ones are enforced.
scope: universal
applies_to: []
tags: [lint, conventions, enforcement]
params: {}
requires: []
conflicts: []
related:
  - tooling/lint-ratchet-with-a-per-file-baseline
  - code/reuse-the-helper-that-exists
  - meta/human-guides-own-shared-conventions
enforced_by: []
status: draft
---

## Rule

When a written convention can be checked from the code's syntax ("use the helper named for the verb",
"nothing outside this folder calls the raw API"), add a lint rule for it, in the repo, alongside the
linter's own rules:

- Keep the rule small, one convention each. Where the linter's built-in restrictions will do (a banned
  global, a banned import), use them instead of writing code.
- Make the error message name what to use instead, not only what is wrong.
- In the document that states the conventions, say which of them a linter enforces, so a reader knows
  which ones still depend on review.

## Why

A convention that lives only in a document is broken by every contributor who has not read it, and
coding agents read it unevenly. A lint error turns up at the moment of breaking it, in the editor, the
commit hook and CI, and a message naming the replacement turns the error into the fix.

## Seen in practice

The source routes all HTTP through a small set of JSON helpers, one per verb. One custom rule reports
a `method` option passed to a verb helper. The linter's built-in banned-globals rule stops a call to
the raw `fetch` outside the API folder, with a message naming the helpers. The developer guide's
section says that the linter enforces its first two bullets.

## Variants

One project keeps all database calls in one API folder by banning the client import elsewhere with the
linter's restricted-imports rule.

The same project bans an inline error-message idiom with the linter's restricted-syntax rule and an AST
selector, and the message names the helper that maps database and network errors to user-facing text.

Two other projects use the restricted-syntax rule the same way: one bans SQL built from template
literals in its controllers, the other bans deprecated event types and casts to `never` in its
mocks.

## Further reading

- [no-restricted-syntax](https://eslint.org/docs/latest/rules/no-restricted-syntax): bans chosen syntax
  by configuration, without a rule of its own.
- [Custom rules](https://eslint.org/docs/latest/extend/custom-rules): how to write one for ESLint.

## In other rule sets

- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-compound/references/form.md#L12)

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: scripts/eslint/json_helpers.mjs
  locator: whole file
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: eslint.config.mjs
  locator: the `quepid-http` block
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: DEVELOPER_GUIDE.md
  locator: Stimulus HTTP conventions, opening line
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/supabase-patterns.mdc
  locator: first sentence
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: app/eslint.config.js
  locator: no-restricted-syntax block
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: eslint.config.js
  locator: no-restricted-syntax blocks
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: eslint.config.js
  locator: no-restricted-syntax block
  origin: unknown
  backed_by: stated
```
