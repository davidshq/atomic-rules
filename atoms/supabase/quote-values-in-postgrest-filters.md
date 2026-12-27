---
number: 262
id: supabase/quote-values-in-postgrest-filters
title: Escape and quote user input in PostgREST filters
kind: rule
summary: In `.or()` filter strings, escape LIKE wildcards in user input and wrap the value in double quotes; a bare comma would start a new condition.
scope: stack
applies_to: [supabase]
tags: [security, escaping, apis]
params: {}
requires: []
conflicts: []
related:
  - database/parameterized-queries
enforced_by: []
status: draft
---

## Rule

When user input goes into a PostgREST filter string, as in `.or("name.ilike...")`:

1. escape the characters that `LIKE` treats as special, with a backslash, and the backslash itself
   first: `\`, `%`, `_`. Then replace each `*` with `_`, which matches any one character, because
   PostgREST reads `*` as `%`;
2. in the whole pattern, double every backslash, those from step 1 included, and then put a backslash
   before each double quote. Wrap the result in double quotes, so that a comma, a dot or a parenthesis
   in the input is not read as filter syntax.

Do both in one shared helper. For a single `.ilike(column, pattern)` call the client passes the
value separately, so only step 1 is needed. Prefer such calls where they will do.

## Why

The filter string is a small language, and a comma separates conditions in it. A search for "red,
green" breaks the query, and a crafted search adds conditions of its own. A backslash is an escape
inside the double quotes too, so one that is not doubled is used up there and never reaches `LIKE`.

## Notes

Added in review (2026-12-23): escaping the double quote, doubling the backslashes and handling `*`. The
last two follow PostgREST's documentation and were not run against a server.

## Further reading

- [PostgREST, URL grammar](https://docs.postgrest.org/en/stable/references/api/url_grammar.html):
  reserved characters, double quotes and backslashes in a filter value.
- [PostgREST, operators](https://docs.postgrest.org/en/stable/references/api/tables_views.html): `*` is
  an alias of `%` in a pattern.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/rails-security/SKILL.md#L221) (part)

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/supabase-standards.mdc
  locator: PostgREST Filter Sanitization
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/rules/supabase-local-standards.mdc
  locator: Search / .or() filters
  origin: unknown
  backed_by: stated
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: docs/architecture/SUPABASE_BEST_PRACTICES.md
  locator: Efficient Queries, "sanitize user input first"
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Always Sanitize User Input in PostgREST Filters
  origin: unknown
  backed_by: stated
```
