---
number: 76
id: code/refuse-to-start-with-a-default-secret
title: Refuse to start with a default secret
kind: rule
summary: In production, or whenever sign-in is on, the program does not start while a secret still has its development default; a warning is not enough.
scope: universal
applies_to: []
tags: [configuration, security, fail-fast]
params: {}
requires: []
conflicts: []
related:
  - code/read-settings-through-one-module
  - code/no-success-message-after-a-failure
enforced_by: []
status: draft
---

## Rule

If the code has a default for a secret (a session key, a signing key, an admin password) to make
development easy, startup checks for it. In production, and in any environment where sign-in is
turned on, the program stops with a message that names the setting. It also rejects a token that is
too short.

## Why

Anyone who can read the source knows the default and can sign a session of their own. A warning in
the log of a program that otherwise works is not read.

## Further reading

- [CWE-1392](https://cwe.mitre.org/data/definitions/1392.html): use of default credentials, with
  examples of products that shipped them.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/rust/security.md#L13) (part)
- [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill/blob/ff8913ca900023b4b50b7d0db54fb9c321d7d29f/skills/security-audit/FRAMEWORK-DEFAULTS.md#L11) (part)

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: docs/dev/DASHBOARD_AUTH.md
  locator: Session secret
  origin: unknown
  backed_by: stated
```
