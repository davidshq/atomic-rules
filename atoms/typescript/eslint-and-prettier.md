---
number: 513
id: typescript/eslint-and-prettier
title: ESLint and Prettier settle TypeScript style
kind: rule
summary: Run ESLint with typescript-eslint, and Prettier, on every file in the commit hook or CI; write no rules of your own for what they cover.
scope: stack
applies_to: [typescript, javascript]
tags: [lint, formatting]
params: {}
requires: []
conflicts: []
related:
  - code/every-exception-carries-its-reason
  - tooling/versioned-pre-commit-hook-installed-by-setup
  - typescript/no-any-in-typescript
enforced_by: []
status: draft
---

## Rule

Every JavaScript and TypeScript file passes ESLint and is formatted with Prettier, with one
configuration that is kept in the repo. Run both in the commit hook or in CI.

- Start from the recommended configs of ESLint and `typescript-eslint`, and put
  `eslint-config-prettier` after them, so that the two tools do not disagree.
- Turn on what those configs leave off: `eqeqeq` with `{ "null": "ignore" }`, and
  `@typescript-eslint/no-non-null-assertion`.
- In plain JavaScript, also turn on `no-var` and `prefer-const`.
- In a React project, add `eslint-plugin-react-hooks` with `rules-of-hooks` and `exhaustive-deps`.
- Fix a finding instead of disabling it. Where the rule is wrong, disable that one rule on that one
  line, with the reason. A type error that cannot be fixed gets `// @ts-expect-error: <reason>`.
- Before suppressing a type error, look for its cause, such as a wrong type further up or a missing
  declaration, and fix that.
- Replace a non-null assertion (`value!`) by moving the check so that the type narrows, or with a type
  guard, not with a cast.
- Do not convert existing code that the task does not change.

## Why

The linter finds these mistakes every time, in the editor and before the merge. A written rule works only
when whoever writes the code remembers it.

## Variants

A stricter project bans `@ts-expect-error` as well, by setting it to `true` in the options of
`@typescript-eslint/ban-ts-comment`.

## Notes

These rules have no atom of their own, because ESLint reports them:

- declare with `const`, never `var`, and compare with `===` (`prefer-const`, `no-var`, `eqeqeq`; was
  atom 402);
- use `@ts-expect-error` with a reason, never `@ts-ignore` (`@typescript-eslint/ban-ts-comment`; was
  atom 404, and atom 408 for the stricter form);
- no non-null assertions (`@typescript-eslint/no-non-null-assertion`; was atom 407).

`typescript/no-any-in-typescript` keeps its atom: the linter reports `any`, but not a cast through
`unknown`.

Written at the library owner's request, not extracted from a repo. The wording is the agent's. The
sources are those of the atoms it replaces.

## Further reading

- [ESLint, eqeqeq](https://eslint.org/docs/latest/rules/eqeqeq): why the strict operators are safer, and
  the `null` option.
- [typescript-eslint, no-non-null-assertion](https://typescript-eslint.io/rules/no-non-null-assertion/):
  an assertion is often a sign that the code is not fully type-safe.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/vue/hooks.md#L23) (part), in hooks for Vue projects that also run on `.ts` files:
  "`eslint --fix` with `eslint-plugin-vue` ... `prettier --write` for formatting."

## Sources

```yaml
- repo: local
  commit: none
  path: session
  locator: request for one linter and formatter atom per stack
  origin: user
  backed_by: stated
  date: 2026-12-25
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Avoid using `var` to declare variables; Use strict equality checks; Prefer modern JavaScript/TypeScript syntax
  origin: unknown
  backed_by: stated
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Avoid non-null assertions
  origin: unknown
  backed_by: stated
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Avoid using `@ts-ignore`
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/LESSONS_LEARNED.md
  locator: 'TypeScript Comments: @ts-expect-error vs @ts-ignore'
  origin: unknown
  backed_by: stated
```
