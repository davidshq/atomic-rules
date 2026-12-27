---
number: 5
id: bash/find-the-script-folder-from-bash-source
title: Find a file's own folder from BASH_SOURCE
kind: rule
summary: Take a script's or library's own folder from `${BASH_SOURCE[0]}`, not from `$0` or the current folder, and check the path again after moving the file.
scope: stack
applies_to: [bash]
tags: [paths, libraries]
params: {}
requires: []
conflicts: []
related:
  - tooling/never-leave-the-shell-in-another-directory
enforced_by: []
status: draft
---

## Rule

Find files that belong to a script relative to the script itself:

```bash
script_dir="$(CDPATH= cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
source "$script_dir/lib/common.sh"
```

In a sourced file, `$0` is the script that sourced it, so only `BASH_SOURCE` gives the right folder.
If the script may be started through a symlink, resolve the link first, for example with `readlink -f`:
this line gives the folder of the link, not of the file.

When you move a script to another level, correct every `..` it uses to find the root.

## Why

A path relative to the current folder works only when the script is started from there. After a
move, `..` still leads to a folder that exists, just the wrong one, so the script fails later and
somewhere else.

## Seen in practice

Scripts moved one level deeper took the parent of the repo for its root.

## Notes

Added in review (2026-12-23), not in the source: `CDPATH=` and `--`, and the symlink case. With
`CDPATH` exported, a plain `cd` went to another folder of the same name and printed it as well.

## Further reading

- [BashFAQ/028](https://mywiki.wooledge.org/BashFAQ/028): how a script finds the files bundled with
  it, and why `$0` is not an option.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_REVIEW_LESSONS_LEARNED.md
  locator: Summary, items 34 and 42
  origin: unknown
  backed_by: incident
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: Directory Setup
  origin: unknown
  backed_by: stated
```
