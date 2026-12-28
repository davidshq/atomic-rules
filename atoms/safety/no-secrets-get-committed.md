---
number: 237
id: safety/no-secrets-get-committed
title: Scan for secrets before finishing or committing
kind: rule
summary: Before finishing a change, and again before a commit or pull request, run the secret-scan skill; never stage or commit a secret, even when told to commit all.
scope: universal
applies_to: []
tags: [secrets, git, security]
params: {}
requires:
  - skills/scan-for-secrets
conflicts: []
related:
  - safety/nothing-private-in-the-repo
  - git/commit-only-on-an-explicit-request
enforced_by: []
status: draft
---

## Rule

Never stage or commit a secret, even when asked to commit everything. Before you finish a change, and
again when the user asks for a commit or a pull request, use the skill
`scan-for-secrets`.

## Why

Once a secret is pushed it stays in the history, and the only repair is to rotate it. A scan takes
seconds, but only helps if it runs before the commit.

## Notes

The rule says when to scan, and `skills/scan-for-secrets` holds the steps, so
that only the rule takes up context in every session.

Added in review (2026-12-22), not in the source: the split into a rule and a procedure, and the Why.

## Further reading

- [GitHub Docs, removing sensitive
  data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository):
  if the data is a secret, first revoke or rotate it. Once that is done, rewriting the history
  is generally not needed.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/security-and-hardening/SKILL.md#L129): "grep the staged diff before committing"
- [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done/blob/bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815/get-shit-done/workflows/map-codebase.md#L343), in a step that writes docs:
  "Scan output files for accidentally leaked secrets before committing."
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/document-generate/SKILL.md#L449) (part), in a skill that writes docs:
  "scan the staged doc content and block on a HIGH credential"

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/rules/no-secrets-in-git.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
  date: 2026-06-28
```
