---
number: 501
id: writing/commit-messages-say-what-and-why
title: A commit message says what changed and why
kind: rule
summary: A subject of up to 72 characters that completes "If applied, this commit will ...", and a wrapped body that names the specific behaviors, files or fixes.
scope: universal
applies_to: []
tags: [commit-messages]
params: {}
requires: []
conflicts: []
related:
  - git/read-the-diff-before-describing-it
enforced_by: []
status: draft
---

## Rule

A commit message has a subject of at most about 72 characters that completes the sentence "If applied,
this commit will ...", and a body wrapped at 72 characters that says what changed and why. The body names the
specific behaviors, files or fixes that changed. It does not say "match the code" or "update specs".
When a commit changes both code and documents, the subject is about the code.

## Why

The log is read by someone looking for when a behavior changed. A subject in that form reads as an
action, and a body with specifics can be found by searching.

## Notes

Changed in review (2026-12-23), on the library owner's decision: a subject of at most about 72
characters, as in `git/draft-a-commit-message-from-the-staged-changes`. The source says about 50.

## Further reading

- [How to Write a Git Commit Message](https://cbea.ms/git-commit/): the source of "If applied, this commit
  will ...". It aims at 50 characters for the subject, as a rule of thumb.
- [git commit](https://git-scm.com/docs/git-commit): git's own advice is a subject of at most 50
  characters, then a blank line.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/git-workflow-and-versioning/SKILL.md#L67)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/docs/guides/ce-commit.md#L60)
- [ghostty-org/ghostty](https://github.com/ghostty-org/ghostty/blob/3b9972e41e7644502d808d324c3ba61697d490cd/.agents/skills/writing-commit-messages/SKILL.md#L32)
- [mcollina/skills](https://github.com/mcollina/skills/blob/80b0da77af6efaed18e8741d9905cac5b95ead08/skills/nodejs-core/rules/commit-and-pr-guideline.md#L166)
- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/commit-reviewer.md#L43) (part)
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/CONTRIBUTING.md#L138) (part)
- [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/docs/technical/skills-hooks-and-plugins.md#L50) (part)
- [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/RELEASE-NOTES.md#L52) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/writing.md
  locator: rule 10, the commit messages bullet
  origin: user
  backed_by: stated
  date: 2026-11-02
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/git.md
  locator: rule 13, "A commit message body names the specific behaviors…"
  origin: user
  backed_by: incident
  date: 2026-11-09
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: .cursor/rules/project-local-standards.mdc
  locator: Commit Message Conventions, prioritize code over docs
  origin: unknown
  backed_by: stated
```
