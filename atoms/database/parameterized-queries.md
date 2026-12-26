---
number: 108
id: database/parameterized-queries
title: 'Parameterized queries: keep SQL text static and bind the values'
kind: rule
summary: Never build SQL by concatenating or templating values, names or fragments; keep the text static in the data layer and pass every value as a parameter.
scope: universal
applies_to: []
tags: [security, escaping, validation]
params:
  data_layer: the folder that holds the SQL statements
requires: []
conflicts: []
related:
  - tooling/encode-a-house-convention-as-a-lint-rule
  - supabase/quote-values-in-postgrest-filters
enforced_by: []
status: draft
---

## Rule

- Write SQL as static text, and pass every value as a bound parameter. Never put a value, a column
  or table name, or a condition into the string, not even one you believe to be constant.
- Keep the statements in the data layer, `{{data_layer}}`, not in controllers or views.
- Where the shape must vary, choose between complete static statements, or check the name against a
  fixed list.
- When input goes into a `LIKE` pattern, escape `%`, `_` and the escape character as well. Binding
  does not do that.

## Why

Injection comes in through the one query someone assembled by hand. A rule that allows "safe"
fragments has to be judged again at every call, while a rule of static text can be checked at a
glance or by a linter.

## Seen in practice

The source enforces it with its linter: a template literal with expressions, or any argument that is
not a literal, is an error when passed to the calls that prepare or run SQL.

## Further reading

- [OWASP, SQL Injection
  Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html):
  bind values as parameters, and map table and column names to a fixed allowlist.

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/database-standards.mdc
  locator: SQL injection; Parameter binding; Wildcards
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/rules/database-local-standards.mdc
  locator: SQL layer (PostgreSQL); Project-specific notes
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: eslint.config.js
  locator: no-restricted-syntax for prepare and exec
  origin: unknown
  backed_by: stated
```
