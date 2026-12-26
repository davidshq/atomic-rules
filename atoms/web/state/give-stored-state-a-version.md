---
number: 430
id: web/give-stored-state-a-version
title: Give stored state a version
kind: rule
summary: State kept in browser storage carries a version number, holds only the fields worth restoring, and is migrated or dropped when its shape changes.
scope: stack
applies_to: [web]
tags: [storage, migration]
params: {}
requires: []
conflicts: []
related:
  - code/validate-at-the-boundary
  - web/never-restore-permissions-from-storage
  - react/server-state-stays-out-of-the-ui-store
  - web/clear-stored-auth-on-sign-out
enforced_by: []
status: draft
---

## Rule

When the app keeps state in browser storage:

- list the fields to store. Do not store the whole state object, and do not store data that belongs
  to the server;
- store a version number with them. When the shape changes, raise it and add a step that converts
  the old form; if that is not worth the effort, drop the old state and start from the defaults;
- keep the names of the storage keys in one place;
- give state that should not last, such as a session, a time after which it is ignored.

## Why

Browser storage outlives every release. The new code starts with whatever some earlier version
wrote, months ago, on a machine you cannot see, and the resulting crash happens to returning users
only.

## Variants

The source uses the `version`, `migrate` and `partialize` options of Zustand's persist middleware.

## Notes

Added here, not in the source: dropping the old state as the alternative to converting it.

## Further reading

- [Zustand: persist](https://zustand.docs.pmnd.rs/reference/middlewares/persist): one library's options for
  choosing the stored fields and converting an old version.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/react-performance/SKILL.md#L294)

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/zustand-standards.mdc
  locator: Persistence
  origin: unknown
  backed_by: stated
```
