---
number: 405
id: typescript/named-exports-not-default
title: Named exports, not default ones
kind: rule
summary: Export by name, and import only from a module's public entry file, never from a file inside it.
scope: stack
applies_to: [typescript, javascript]
tags: [modules, imports]
params: {}
requires: []
conflicts: []
related:
  - code/one-word-per-concept
enforced_by: []
status: draft
---

## Rule

- Export functions, classes and components by name. Use a default export only where a framework
  demands one.
- Import from the top level of another module, `from '../search'`, not from a file within it, `from
  '../search/lib/parse'`. If something you need is not exported there, export it on purpose.
- Files inside a module import each other directly, never through the module's own entry file, which
  makes a circular import. Do not add an entry file to a folder that is not a module of its own.

## Why

A default export can be given another name in every file that imports it, so a search for the name
misses uses. An import from inside a module ties you to files its owner believes are free to move.

## Notes

Added in review (2026-12-23), not in the source: the last bullet, on the limits of entry files.

## Further reading

- [Google TypeScript Style Guide](https://google.github.io/styleguide/tsguide.html): use named exports in all code, because a default export has no
  canonical name.
- [Please stop using barrel files](https://tkdodo.eu/blog/please-stop-using-barrel-files): how entry
  files that re-export a folder lead to circular imports.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/typescript-patterns/SKILL.md#L367): "Prefer explicit named exports over default exports, and re-export
  at the public edge so consumers import from the module that owns the type - not from deep internals"
- [mcollina/skills](https://github.com/mcollina/skills/blob/80b0da77af6efaed18e8741d9905cac5b95ead08/skills/node/rules/modules.md#L64) (part), in a guide to TypeScript modules on Node.js: "Prefer named exports
  for better refactoring and tree-shaking"
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/es-modules/SKILL.md#L22) (part), in a rule about ES modules: "Default exports are
  fine but named exports scale better in large codebases"

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: DEVELOPER_GUIDE.md
  locator: Use native ES2015 module syntax; Use named exports
  origin: unknown
  backed_by: stated
```
