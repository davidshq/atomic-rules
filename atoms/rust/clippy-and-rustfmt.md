---
number: 512
id: rust/clippy-and-rustfmt
title: Clippy and rustfmt settle Rust style
kind: rule
summary: Run Clippy with warnings as errors, and rustfmt, in the commit hook or CI; write no style rules or checks of your own for what they cover.
scope: stack
applies_to: [rust]
tags: [lint, formatting]
params: {}
requires: []
conflicts: []
related:
  - code/every-exception-carries-its-reason
  - tooling/versioned-pre-commit-hook-installed-by-setup
enforced_by: []
status: draft
---

## Rule

Every crate passes `cargo clippy --workspace --all-targets -- -D warnings` and `cargo fmt --all --check`.
Run both in the commit hook or in CI, and keep any configuration in the repo. Fix a finding instead of
allowing it. Where the lint is wrong, put `#[allow(clippy::<lint>)]` on the smallest item, with the
reason.

## Why

Most Clippy lints only warn by default, and a warning that fails nothing is soon ignored. Both tools
come with the Rust toolchain, so they cost no extra dependency.

## Notes

It replaces no other atom. Written at the library owner's request, not extracted from a repo. The
wording is the agent's.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/rules/rust/coding-style.md#L12)

## Sources

```yaml
- repo: local
  commit: none
  path: session
  locator: request for one linter and formatter atom per stack
  origin: user
  backed_by: stated
  date: 2026-12-25
```
