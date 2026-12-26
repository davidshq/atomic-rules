---
number: 254
id: sourcing/dependency-license-policy-in-ci
title: Check dependency licenses in CI
kind: guard
summary: A dependency checker in CI refuses a dependency whose license the project's policy excludes.
scope: universal
applies_to: []
tags: [licenses, dependencies, ci]
params:
  checker: the tool and where it runs
requires: []
conflicts: []
related:
  - sourcing/classify-outside-code-by-what-may-be-taken
enforced_by: []
status: draft
---

## Check

{{checker}} runs in CI and fails when a dependency, direct or transitive, carries a license the
policy excludes. The config's header names the written policy it enforces.

## Why

A dependency brings code in by a route that no rule about copying code sees. A copyleft license can
arrive three levels down.

## Variants

The source uses `cargo deny check` in its Rust CI, with no GPL code by way of a crate.

## Further reading

- [cargo-deny licenses](https://embarkstudios.github.io/cargo-deny/checks/licenses/index.html): checks that
  every crate has license terms you accept.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-review-and-quality/SKILL.md#L294) (part)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-pov/references/agents/project-grounding-scout.md#L13) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: deny.toml
  locator: header and license policy
  origin: unknown
  backed_by: stated
```
