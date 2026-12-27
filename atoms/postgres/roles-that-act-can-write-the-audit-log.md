---
number: 191
id: postgres/roles-that-act-can-write-the-audit-log
title: Roles that act can write the audit log
kind: rule
summary: Every role that can take an audited action may add its own entry to the audit log; test it as that role, because a refused entry is easy to miss.
scope: stack
applies_to: [postgres, supabase]
tags: [audit, row-level-security]
params: {}
requires: []
conflicts: []
related:
  - postgres/audit-columns-are-stamped-by-the-database
  - postgres/check-every-query-when-a-policy-changes
enforced_by: []
status: draft
---

## Rule

When you give a role an action that the audit log records, check in the same change that the log's
insert policy accepts an entry from that role, for the user's own id only. Reading the log is a
permission of its own. Add a test that performs the action as the least privileged role that has it,
and looks for the entry.

## Why

The policy is often written for administrators, and roles are added later. Their actions then
succeed and leave no trace.

## Seen in practice

Curators could approve and reject entries, but the log accepted rows from administrators only.

## Notes

The test was added in extraction.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Audit log RLS must match RBAC moderators
  origin: unknown
  backed_by: incident
```
