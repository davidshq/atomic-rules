---
number: 143
id: git/draft-a-commit-message-from-the-staged-changes
title: Draft a commit message from the staged changes
kind: procedure
summary: On request, read the staged diff and the recent log, stop at anything secret, and hand over a commit message as text without committing.
scope: universal
applies_to: []
tags: [commit-messages]
params: {}
requires: []
conflicts: []
related:
  - git/read-the-diff-before-describing-it
  - git/commit-only-on-an-explicit-request
  - writing/commit-messages-say-what-and-why
  - git/prepare-the-staged-changes-for-a-commit
enforced_by: []
status: draft
---

## Steps

When the user asks for a commit message:

1. Run `git status`, `git diff --cached` and `git log -8 --oneline`. Describe staged changes only.
   If nothing is staged, say so and stop; do not stage anything and do not invent a message.
2. Look through the staged paths and the diff for keys, tokens and environment files. If there are
   any, warn the user and stop.
3. Write a subject in the imperative, about 72 characters at most, in the style of the recent log.
   If the changes need it, add one to three bullets that say why the change was made.
4. If the staged changes hold two unrelated things, say so and suggest how to split them.
5. Reply with the message in a block that can be copied, one line on which files it covers, and a
   note if there are unstaged or untracked files.

Do not run `git add` or `git commit`. If the user named a focus ("stress the tests"), use it, but
leave out nothing important.

## Why

The user commits, so what they need is text they can paste. Reading the staged diff each time keeps
the message true to what will be committed, not to what the session happened to work on.

## Notes

Added here, not in the sources: step 4.

## Further reading

- [git commit, discussion](https://git-scm.com/docs/git-commit): a short summary line, a blank line, then the explanation. It
  suggests 50 characters for the first line.
- [Google, writing good CL descriptions](https://google.github.io/eng-practices/review/developer/cl-descriptions.html): say what changes and why, with the
  first line written as an order.

## In other rule sets

- [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/conventional-commit-review/SKILL.md#L1)
- [ghostty-org/ghostty](https://github.com/ghostty-org/ghostty/blob/3b9972e41e7644502d808d324c3ba61697d490cd/.agents/skills/writing-commit-messages/SKILL.md#L1)
- [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/blob/95227c7c981aa64e97c2398cb3d704e2612fe4b7/src/plugins/opencode/commands/caveman-commit.md#L1)

## Sources

```yaml
- repo: davidshq/tasks-api
  commit: e0bd83ff0bc8
  path: .cursor/commands/ccm.md
  locator: whole command
  origin: unknown
  backed_by: stated
- repo: davidshq/obsidian-plugins-advanced
  commit: 78d2cd7abfd1
  path: .cursor/commands/commit-message.md
  locator: first line
  origin: user
  backed_by: stated
```
