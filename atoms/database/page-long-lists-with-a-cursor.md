---
number: 107
id: database/page-long-lists-with-a-cursor
title: Page long lists with a cursor
kind: rule
summary: For lists that can grow long, page by the last row seen, on a unique sort order such as `(created_at, id)`, not by a growing offset.
scope: universal
applies_to: []
tags: [performance, pagination, keyset]
params: {}
requires: []
conflicts: []
related: []
enforced_by: []
status: draft
---

## Rule

Order the list by columns that together are unique, such as `(created_at, id)`, with an index on
them. Ask for the rows after the last one you have. Use an offset only for lists that stay short.

## Why

For an offset the database reads and drops all the rows before it, so every further page is slower.
A row added meanwhile also shifts the pages, and the reader sees an entry twice or not at all.

## Notes

The effect of rows added meanwhile was added in extraction.

## Further reading

- [Use The Index, Luke, no offset](https://use-the-index-luke.com/no-offset): why a big offset is slow,
  and what a new row does to the pages.
- [PostgreSQL, LIMIT and OFFSET](https://www.postgresql.org/docs/current/queries-limit.html): the skipped rows still have to be computed.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/prisma-patterns/SKILL.md#L199)

## Sources

```yaml
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: docs/architecture/SUPABASE_BEST_PRACTICES.md
  locator: Efficient Queries
  origin: unknown
  backed_by: stated
```
