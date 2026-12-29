---
number: 438
id: web/never-trust-the-client
title: 'Never trust the client: enforce it on the server'
kind: rule
summary: Hiding or disabling a control by permission is only a convenience; the same permission is checked on the server for every action it protects.
scope: stack
applies_to: [web]
tags: [security, permissions]
params: {}
requires: []
conflicts: []
related:
  - supabase/confirm-the-user-on-the-server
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

The server takes the user's role and plan from data that the user cannot write, never from a field that
the client sends or the user can edit. The client may say which organization it wants; the server checks
that the user belongs to it.

## Why

Anyone can call the endpoint without the interface. A check that exists only in the browser protects
nothing, and the hidden button makes it look protected.

## Notes

The test was added in extraction.

Added in review (2026-12-27), not in the source: where the server takes the role from, and the check on the
organization.

## Further reading

- [OWASP: Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html): check
  the permission on every request, wherever it comes from.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/.github/prompts/security-review.prompt.md#L26): "never trust client-supplied user IDs or roles"
- [alibaba/open-code-review](https://github.com/alibaba/open-code-review/blob/a5f10efa1469f3e59fde8b6326e674a8eafb448c/internal/config/rules/rule_docs/php.md#L45), in a review guide for PHP:
  "Authorization enforced only in a client, template, or hidden control"
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/security-and-hardening/SKILL.md#L69) (part): "Never trust client-side validation as a security boundary"
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/review/specialists/cross-cutting.md#L38) (part): "Data validated on the frontend but not the backend"
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/skill/reference/harden.md#L264) (part): "Never trust client-side only"

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/dev/CODE_STYLE.md
  locator: Authorization (RBAC)
  origin: unknown
  backed_by: stated
```
