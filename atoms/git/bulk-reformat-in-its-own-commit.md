---
number: 140
id: git/bulk-reformat-in-its-own-commit
title: A bulk reformat is its own commit, listed for blame to skip
kind: rule
summary: Running a formatter across many files is a commit with no other change, and its hash as it lands on main goes into .git-blame-ignore-revs.
scope: universal
applies_to: []
tags: [formatting, blame]
params: {}
requires: []
conflicts: []
related:
  - writing/smallest-diff-no-churn
  - code/style-from-config-then-guidelines-then-code
enforced_by: []
status: draft
---

## Rule

- When a formatter or an autocorrecting linter is run over files that the task did not otherwise
  change, commit that run alone, with no behavior change mixed in.
- Add the commit's full hash, as it appears on the main branch, to `.git-blame-ignore-revs`, with a
  comment naming the tool and the files. Where pull requests are squash-merged, the reformat needs its
  own pull request, and the hash to record is the squashed one.

## Why

A reformat touches every line it passes over, so `git blame` stops pointing at the change that last
meant something. Kept apart, it can be skipped: GitHub reads the file by name, and locally
`git config blame.ignoreRevsFile .git-blame-ignore-revs` does the same. Mixed into a feature commit,
it hides the feature's real lines and cannot be skipped without hiding them too.

## Further reading

- [GitHub Docs, ignore commits in the blame
  view](https://docs.github.com/en/repositories/working-with-files/using-files/viewing-and-understanding-files):
  how GitHub reads `.git-blame-ignore-revs`.
- [git blame](https://git-scm.com/docs/git-blame): `--ignore-revs-file`. The newest Git reads the file at the root of the
  repo without any setting.

## Sources

```yaml
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: .git-blame-ignore-revs
  locator: whole file
  origin: unknown
  backed_by: stated
- repo: o19s/quepid
  commit: 180f2b209fe1
  path: docs/js_tooling.md
  locator: Formatting conventions, end of the Prettier paragraph
  origin: unknown
  backed_by: stated
```
