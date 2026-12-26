---
number: 514
id: web/stylelint-and-prettier
title: Stylelint and Prettier settle CSS style
kind: rule
summary: Run Stylelint with its standard config, and Prettier, on every stylesheet in the commit hook or CI; write no rules of your own for what they cover.
scope: stack
applies_to: [web]
tags: [css, lint, formatting]
params: {}
requires: []
conflicts: []
related:
  - code/every-exception-carries-its-reason
  - tooling/versioned-pre-commit-hook-installed-by-setup
  - web/undefined-css-variables-fail-the-check
enforced_by: []
status: draft
---

## Rule

Every stylesheet passes Stylelint, starting from `stylelint-config-standard`, and is formatted with
Prettier, with one configuration that is kept in the repo. Run both in the commit hook or in CI. Fix a
finding instead of disabling it. Where the rule is wrong, disable that one rule on that one line, with
the reason.

## Why

A browser skips CSS it does not understand without an error, so a mistake shows up only as a page that
looks wrong. The linter reports it by file and line.

## Notes

It replaces no other atom. `web/undefined-css-variables-fail-the-check` keeps its own: in a trial, Stylelint's
`no-unknown-custom-properties` also reported variables that another stylesheet defines, and it does not
read scripts.

Written at the library owner's request, not extracted from a repo. The wording is the agent's.

## In other rule sets

- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/docs/generated/rules-catalog.md#L70)

## Sources

```yaml
- repo: local
  commit: none
  path: session
  locator: request for one linter and formatter atom per stack
  origin: user
  backed_by: stated
  date: 2026-12-25
```
