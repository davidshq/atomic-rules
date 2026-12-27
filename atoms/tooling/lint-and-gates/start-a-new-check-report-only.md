---
number: 393
id: tooling/start-a-new-check-report-only
title: Start a new check report-only and earn strict mode
kind: rule
summary: A new check that may raise false alarms ships reporting without failing, with a --strict flag; make it fail builds after watching its false-positive rate.
scope: universal
applies_to: []
tags: [gates, false-positives, ci]
params: {}
requires: []
conflicts: []
related:
  - meta/enforce-a-rule-that-text-did-not-hold
  - testing/prove-a-new-check-can-fail
  - workflow/check-the-existing-tool-before-building-a-new-check
enforced_by: []
status: draft
---

## Rule

- A new check whose accuracy is not yet known exits 0 by default and prints its findings. A `--strict`
  flag makes it fail. Turn strict on in CI only after watching how often it is wrong.
- Read structured inputs with a parser, not a grep (a package's scripts from its JSON), and enumerate
  files through `git ls-files`, not a filesystem walk that picks up scratch copies.
- Give it a self-test mode that runs it against known inputs.

## Why

A check that cries wolf gets disabled, and then a green run asserts something nobody verifies.

## Seen in practice

A coverage check was written naively twice in one day and was wrong both times: scraping the whole
package file reported seven mismatches where there was one, and a filesystem walk counted 3,496 test
files where there were 656, because a mutation-testing sandbox held six copies of the source tree.

## Further reading

- [Static analysis at Google](https://abseil.io/resources/swe-book/html/ch20.html): only tools with a low
  false-positive rate are deployed, because developers do not use the others.

## In other rule sets

- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/content-security-policy/references/rule.md#L339) (part)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: scripts/verify-manual-coverage-docs.mjs
  locator: header comment
  origin: unknown
  backed_by: incident
```
