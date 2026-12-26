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

## Sources

```yaml
- repo: davidshq/mac-store-crawler
  commit: 170bedcc0887
  path: .cursor/rules/configuration.mdc
  locator: Adding New Configuration
  origin: unknown
  backed_by: stated
```
