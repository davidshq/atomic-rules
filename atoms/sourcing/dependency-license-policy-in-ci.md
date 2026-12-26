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

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: deny.toml
  locator: header and license policy
  origin: unknown
  backed_by: stated
```
