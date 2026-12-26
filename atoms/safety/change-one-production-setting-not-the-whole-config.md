---
number: 226
id: safety/change-one-production-setting-not-the-whole-config
title: Change one production setting, not the whole configuration
kind: rule
summary: To change one setting of a hosted service, set that one through its dashboard or API; never push a local configuration file that carries the rest.
scope: universal
applies_to: []
tags: [configuration, deployment]
params: {}
requires: []
conflicts: []
related:
  - safety/verify-the-backup-on-disk-before-a-production-change
  - code/send-only-the-fields-you-own
  - safety/a-yes-covers-one-action
  - database/promote-a-schema-change-to-production
enforced_by: []
status: draft
---

## Rule

When one setting of a production service has to change, change only that one: in the dashboard, or
with an API call that names only that field. Read the value back afterwards.

Do not use a command that uploads a whole local configuration file, unless that file is meant to
describe production. If the user asks for one, first list everything it would change, or say that
the tool offers no preview, and get a yes for that.

## Why

A local configuration file describes the development setup. Pushing it to fix one address also
overwrites the sign-in rules, the limits and the addresses that somebody set in the dashboard, and
nothing reports the loss.

## Seen in practice

A service's command to push configuration replaces the whole sign-in section and has no dry run. A
push meant to correct one address would also switch email confirmation, and a later one would point
production sign-ins back at localhost.

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/skills/production-cloud-promotion/SKILL.md
  locator: Auth URL changes on linked projects
  origin: unknown
  backed_by: stated
```
