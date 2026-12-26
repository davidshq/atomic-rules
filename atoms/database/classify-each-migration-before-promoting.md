---
number: 101
id: database/classify-each-migration-before-promoting
title: Classify each migration before promoting it
kind: procedure
summary: Before a production push, label each pending migration expand-only, data-transform, can-fail or destructive in chat, with production row counts.
scope: universal
applies_to: []
tags: [migrations, production, data-loss]
params: {}
requires: []
conflicts: []
related:
  - safety/verify-the-backup-on-disk-before-a-production-change
  - safety/promote-only-a-tip-ci-passed
enforced_by: []
status: draft
---

## Steps

1. List the migrations the push will apply.
2. Classify each and state the verdict in chat. Say "no data loss: expand-only" out loud; silence reads
   as "not checked".
   - **Expand-only:** new table, function or nullable column, replaced function with the same
     signature, widened constraint.
   - **Data-transform:** an apply-time `UPDATE`, `DELETE` or backfill. Count the affected rows **on the
     production database** with the same predicate and say the number. Local or seed counts do not
     transfer.
   - **Can fail on existing rows:** a new NOT NULL, UNIQUE, CHECK or foreign-key constraint. Count the
     production rows that violate it and say the number; a non-zero count needs a data-transform first.
   - **Destructive:** dropped table or column, truncate, dropped constraint, narrowed type. Needs the
     user's explicit sign-off, naming what is lost.
3. Only after that, push.

## Why

A verified backup lets you recover from data loss; it does not tell you that a migration causes it.
Reading what each statement does to existing rows is the separate check.

## Notes

Only statements at the top level run at apply time. An `UPDATE` inside a function body is stored text
until the function is called. Search for apply-time statements anchored to the start of the line, or
every function body will look destructive.

Added in review (2026-12-21), not in the source: the "can fail on existing rows" class; the source has
three classes.

## Further reading

- [GitLab, avoiding downtime in
  migrations](https://docs.gitlab.com/development/database/avoiding_downtime_in_migrations/): goes
  through operations that may need downtime, with the impact of each.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/deprecation-and-migration/SKILL.md#L191) (part)
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/sql.md#L4) (part)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-code-review/references/personas/data-migration-reviewer.md#L54) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/skills/production-cloud-promotion/SKILL.md
  locator: Phase 2, data-loss review
  origin: unknown
  backed_by: stated
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/production-cloud-promotion.mdc
  locator: classify sentence
  origin: unknown
  backed_by: stated
```
