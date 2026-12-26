---
number: 438
id: web/never-trust-the-client
title: 'Never trust the client: the server enforces what the interface hides'
kind: rule
summary: Hiding or disabling a control by permission is only a convenience; the same permission is checked on the server for every action it protects.
scope: stack
applies_to: [web]
tags: [security, permissions]
params: {}
requires: []
conflicts: []
related:
  - supabase/ask-the-server-who-the-user-is-before-sensitive-work
  - supabase/row-level-security-on-every-exposed-table
  - supabase/never-authorize-from-data-the-user-can-edit
enforced_by: []
status: draft
---

## Rule

When you hide a button, a tab or a route from users without a permission, check that the server or
the database refuses the action to the same users. Test it by calling the endpoint directly as such
a user. In the interface, ask for the specific permission (`user:ban`), not for "is an
administrator".

## Why

Anyone can call the endpoint without the interface. A check that exists only in the browser protects
nothing, and the hidden button makes it look protected.

## Notes

The test was added in extraction.

## Further reading

- [OWASP: Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html): check
  the permission on every request, wherever it comes from.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/dev/CODE_STYLE.md
  locator: Authorization (RBAC)
  origin: unknown
  backed_by: stated
```
