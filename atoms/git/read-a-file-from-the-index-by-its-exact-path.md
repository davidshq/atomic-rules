---
number: 152
id: git/read-a-file-from-the-index-by-its-exact-path
title: Read a stored file by its exact path
kind: rule
summary: In code, read a file from the index with `git cat-file blob ":0:<path>"`, not `git show ":<path>"`, and test with names like `x[1].txt`.
scope: universal
applies_to: []
tags: [scripts, paths]
params: {}
requires: []
conflicts: []
related:
  - code/pass-arguments-as-a-list-not-a-shell-string
enforced_by: []
status: draft
---

## Rule

Git reads many path arguments as patterns, and `:<path>` can also mean something else. A program
that reads file contents from Git:

- uses `git cat-file blob ":0:<path>"` for the index, and `git cat-file blob "<commit>:<path>"` for
  a commit;
- puts `--literal-pathspecs` after `git` for commands that take paths;
- is tested with file names such as `x[1].txt`, `1:notes.txt` and one with a space.

## Why

For a file that is not in the index, `git show ":x[1].txt"` takes the name as a pattern, prints a
commit and reports success. `:1:notes.txt` means "stage 1 of notes.txt". The program then works with
the wrong content.

## Seen in practice

An editor extension met both cases in its own review feature.

## Notes

Both cases were run before this was written. `--literal-pathspecs` and the form for a commit were
added in extraction.

## Further reading

- [gitrevisions](https://git-scm.com/docs/gitrevisions): what `:<n>:<path>` means, and that 0 is the default stage.
- [gitglossary, pathspec](https://git-scm.com/docs/gitglossary): the special meaning of a leading colon.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/interactive-review
  commit: e9f366cf725d
  path: docs/test-strategy.md
  locator: Lessons from the defects, first bullet
  origin: unknown
  backed_by: incident
```
