---
number: 388
id: tooling/scheduled-dependency-audit
title: A scheduled audit of the dependencies
kind: guard
summary: CI checks shipped dependencies for known vulnerabilities on every pull request and on a weekly schedule, so new advisories surface without a code change.
scope: universal
applies_to: []
tags: [ci, dependencies, security]
params:
  audit_command: the package manager's audit command, limited to production dependencies
requires: []
conflicts: []
related:
  - tooling/gate-on-an-allowlist-of-expected-findings
  - sourcing/check-maintenance-before-adding-a-dependency
enforced_by: []
status: draft
---

## Check

A CI workflow runs the package manager's vulnerability audit over the dependencies that ship
(`{{audit_command}}`) on pull requests, on the main branch, and on a weekly schedule. It can also be
started by hand.

## Why

An advisory is published against a version you already use, so nothing in the repo changes on the
day you become vulnerable. An audit that runs only on changes stays silent in a quiet repo. Leaving
out development dependencies keeps the check on what users receive.

## Variants

The source runs `npm audit --omit=dev`, on Mondays.

## Notes

A blocking audit can stop unrelated pull requests on the day an advisory appears. A project that
minds that can let only the scheduled run fail.

Added in review (2026-12-23), not in the source: GitHub turns scheduled workflows off in a public repo
after 60 days without activity, which is when this audit matters most. Turn on the host's own
vulnerability alerts as well.

## Further reading

- [Events that trigger workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows):
  scheduled workflows in a public repo are disabled after 60 days without activity.
- [Using Components with Known Vulnerabilities](https://owasp.org/www-project-top-ten/2017/A9_2017-Using_Components_with_Known_Vulnerabilities):
  OWASP advises monitoring the components you use continuously, with tools that automate it.

## In other rule sets

- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/SECURITY.md#L59)
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/CONTRIBUTING.md#L321)
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/agents/security-auditor.md#L37) (part)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/laravel-security/SKILL.md#L939) (part)
- [thedaviddias/Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist/blob/4bab469fa87246679a299596e619e730a174e1f9/skills/dependency-audit/SKILL.md#L26) (part)

## Sources

```yaml
- repo: davidshq-contribute/app-store-scraper-ts
  commit: 92a697bd1e84
  path: .github/workflows/security-audit.yml
  locator: whole file
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/security-standards.mdc
  locator: Dependency security
  origin: unknown
  backed_by: stated
```
