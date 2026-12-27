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

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/security-and-hardening/SKILL.md#L47)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/mybatis-patterns/SKILL.md#L72)
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/clojure.md#L50)
- [antfu/skills](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/nitro/references/features-database.md#L59)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-compound/references/agents/security-sentinel.md#L55)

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
