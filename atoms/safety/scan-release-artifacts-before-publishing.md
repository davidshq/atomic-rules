---
number: 245
id: safety/scan-release-artifacts-before-publishing
title: Scan release artifacts before publishing them
kind: rule
summary: Build the release files as a candidate that publishes nothing, then scan each for private paths and license problems before the tag is pushed.
scope: universal
applies_to: []
tags: [release, privacy, licenses]
params: {}
requires: []
conflicts: []
related:
  - safety/nothing-private-in-the-repo
enforced_by: []
status: draft
---

## Rule

Before a release, build its files as a candidate: run the release workflow in a mode that publishes
nothing and keeps the files as artifacts. Download them into a new empty scratch folder. Scan each for
private paths and names, and run the project's license check on them. A fault is fixed on the branch,
and the candidate is built again.

## Why

A build embeds things the source does not show: the build machine's paths in debug information,
bundled third-party files with their own licenses. The only way to see what will be published is to
look at the files that will be published.

## Further reading

- [Reproducible Builds, build path](https://reproducible-builds.org/docs/build-path/): most compilers
  write the path of the source into the debug information, and some flags prevent it.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/docs/releases/2.0.0-rc.1/publication-readiness.md#L134) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: .claude/skills/release/SKILL.md
  locator: section 5, items 1 and 2
  origin: user
  backed_by: stated
  date: 2026-12-01
```
