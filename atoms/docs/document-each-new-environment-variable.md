---
number: 120
id: docs/document-each-new-environment-variable
title: Document each new environment variable where it is set
kind: rule
summary: A change that adds an environment variable also adds it to the example file, with its default and what it does, and describes it where the code reads it.
scope: universal
applies_to: []
tags: [configuration, environment]
params:
  env_docs: where variables are documented, such as `.env.example` or a page in the docs
requires: []
conflicts: []
related:
  - code/read-settings-through-one-module
  - docs/code-change-updates-its-docs-in-the-same-change
enforced_by: []
status: draft
---

## Rule

When a change adds an environment variable, add it to {{env_docs}} in the same change, with its
default value and a one-line description of what it does. Describe it at the place in the code that
reads it as well: what it does, its type and its default.

## Why

An undocumented variable is found by the next person as a failure to start, or worse, as a default
they did not know they were using.

## Further reading

- [Config](https://12factor.net/config): the codebase should be fit to publish at any moment without
  exposing a credential, so an example file holds no real ones.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/security-reviewer.md#L89) (part)
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/plugin-dev/skills/mcp-integration/SKILL.md#L188) (part)
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/docs/tips/repo-docs-for-agents.md#L38) (part)

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/rules/configuration.mdc
  locator: Adding New Configuration
  origin: unknown
  backed_by: stated
```
