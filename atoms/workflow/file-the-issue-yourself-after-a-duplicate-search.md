---
number: 473
id: workflow/file-the-issue-yourself-after-a-duplicate-search
title: File the issue yourself, after searching for duplicates
kind: procedure
summary: Asked to file text as an issue, search open and closed issues, settle the repo, then create it with the command-line tool and report the link.
scope: stack
applies_to: [github]
tags: [issues, triage]
params: {}
requires: []
conflicts: []
related:
  - workflow/track-significant-work-in-an-issue
  - safety/nothing-private-in-the-repo
enforced_by: []
status: draft
---

## Steps

When the user asks to file some text as a GitHub issue:

1. Settle the repo: the one that holds the file the text came from. If that is unclear, ask; do not
   guess.
2. Search open and closed issues for the same work. If one exists, show it and ask whether to file a
   new one, add to that one, or stop.
3. Take the title from the first line of the text, without heading marks. If that line is no title,
   write a one-line summary.
4. Check the text for secrets and private paths, then use all of it as the body, with its markdown
   kept. If it describes a security hole and the repo is public, stop and suggest the repo's private
   reporting instead.
5. Create the issue with `gh issue create --title ... --body-file ...`, so that nothing prompts. Add
   labels only if the user asked for them; you may suggest some.
6. Report the issue's link from the command's output.

Do not hand the user a command to run or text to paste.

## Why

The request is for an issue, not for instructions on how to make one. The two mistakes that are
awkward to undo are a duplicate and an issue in the wrong repo, and both are checked before anything
is created.

## Notes

Added here, not in the source: the check for private text in step 4, and (2026-12-23) the one for a
security hole.

## Further reading

- [Privately reporting a security vulnerability](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-a-vulnerability/privately-reporting-a-security-vulnerability):
  how to reach a public repo's maintainers without a public issue.
- [gh issue create](https://cli.github.com/manual/gh_issue_create): the command and its `--body-file`.

## In other rule sets

- [kentcdodds/kcd-skills](../../research/93--kentcdodds--kcd-skills--2026-12-23.md)
- [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/CONTRIBUTING.md#L39) (part)
- [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/SUPPORT.md#L5) (part)

## Sources

```yaml
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/rules/github-issues-standards.mdc
  locator: whole rule
  origin: unknown
  backed_by: stated
- repo: davidshq/mac-ai
  commit: e1086efd969d
  path: .cursor/commands/github-issues.md
  locator: whole command
  origin: unknown
  backed_by: stated
```
