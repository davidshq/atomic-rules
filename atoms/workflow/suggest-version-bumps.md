---
number: 491
id: workflow/suggest-version-bumps
title: Suggest a version bump, but ask first
kind: rule
summary: When a change seems to need a new version, say so and suggest patch, minor or major; change the version only after the user says yes, except an agent plugin's.
scope: universal
applies_to: []
tags: [versioning, releases, caching]
params: {}
requires: []
conflicts: []
related:
  - workflow/settle-the-version-before-the-merge
  - docs/changelog-with-the-change
  - tooling/stamp-each-build
enforced_by: []
status: draft
---

## Rule

When a change seems to call for a new version (a fix or feature that users see, a coming release or
pull request), ask whether to raise it, and suggest patch, minor or major with the reason. Do not
change the version without a yes.

The exception is an agent plugin, because users get a change only under a new version. When you change
anything of it that they receive (a command, a hook, a skill, a manifest), raise its patch version in the
same change without asking, in every file that holds it, and say that you did. If the change seems to call
for a minor or major version, ask whether to make it that instead.

When preparing a commit, also say if the version has not changed since the last released one.

## Why

A version number is a promise to users about what changed, so the choice is the user's. It is also
easily forgotten, so the agent should raise it.

## Notes

Added in review (2026-12-26), not in the source: the exception for agent plugins.

Merged in review (2026-12-27): `tooling/bump-plugin-version` was folded into this atom.

## Further reading

- [Semantic Versioning](https://semver.org/): what patch, minor and major mean.
- [Versions and updates](https://code.claude.com/docs/en/plugins/loading): a version set in a plugin's
  manifest keeps every user on the cached copy until it changes, however many commits are pushed.

## In other rule sets

- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/plugin-dev/skills/plugin-structure/SKILL.md#L399) (part): "Update version in plugin.json for releases"
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/AGENTS.md#L218) (part)
- [garrytan/gstack](https://github.com/garrytan/gstack/blob/7759d3ca1944ef68754329adaaa659d7b27ef9e5/ship/sections/release-prep.md#L58) (part)
- [mattpocock/skills](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/.agents/install-block.md#L9) (part): "Those routes reinstall only when the `version` in `plugin.json` changes."
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/CLAUDE.md#L302) (part): "Bump when: skill content changes"

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: CLAUDE.md
  locator: Verification, last bullet
  origin: unknown
  backed_by: stated
  date: 2026-09-23
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/prep-for-commit.md
  locator: second and third bullets
  origin: user
  backed_by: stated
- repo: davidshq/ruledex-store
  commit: 0b354060d794
  path: osc/hello-ltr/.cursor/commands/prepare-for-commit.md
  locator: bullets on the version
  origin: user
  backed_by: stated
- repo: davidshq/chronicle
  commit: 454d9554bbd1
  path: docs/DEVELOPMENT.md
  locator: Note, "Claude Code caches plugins by version"
  origin: unknown
  backed_by: stated
```
