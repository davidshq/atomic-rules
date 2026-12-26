---
number: 151
id: git/prepare-the-staged-changes-for-a-commit
title: Prepare the staged changes for a commit
kind: procedure
summary: Before a commit, check the staged changes for lost functionality, bring the changelog and docs up to date, and suggest a version and a message.
scope: universal
applies_to: []
tags: [changelog, versioning, commit-messages]
params:
  changelog: the path of the changelog
requires: []
conflicts: []
related:
  - git/draft-a-commit-message-from-the-staged-changes
  - docs/changelog-entry-ships-with-the-change
  - workflow/suggest-a-version-bump-but-ask
  - docs/keep-a-dated-decision-log
  - review/review-the-sessions-own-changes
enforced_by: []
status: draft
---

## Steps

When the user asks to prepare a commit, work from what is staged:

1. Compare the staged diff with the last commit and look for functionality that was lost by
   accident. Report it before anything else.
2. Update `{{changelog}}`. Read the commits back to the last one that changed the version, and add
   whatever they shipped that has no entry yet.
3. Say whether the version has changed since that commit, and recommend patch, minor or major with a
   reason. Do not change it yourself.
4. Update the documents the changes made untrue. Say whether a decision was made that belongs in the
   decision log.
5. If files were added, check that whatever packs, installs or deploys the project includes them.
6. Suggest a short commit message.

End with the list of files you edited, because they are not staged. Do not stage or commit.

## Why

These are the steps that are skipped when a commit is made in a hurry, and each is expensive to
repair afterwards: a changelog with holes, a release without its new file, a feature that went
missing in a refactor.

## Notes

Added here, not in the sources: the closing list of unstaged files.

## Further reading

- [Keep a Changelog](https://keepachangelog.com/en/1.1.0/): a changelog is for humans, with an entry for
  every version.
- [Semantic Versioning](https://semver.org/): when to raise the patch, minor or major number.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: .cursor/commands/prep-for-commit.md
  locator: whole command
  origin: user
  backed_by: stated
- repo: o19s/hello-ltr
  commit: 39365b384377
  path: .cursor/commands/prepare-for-commit.md
  locator: whole command
  origin: user
  backed_by: stated
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: .cursor/commands/commit-message.md
  locator: second line
  origin: user
  backed_by: stated
```
