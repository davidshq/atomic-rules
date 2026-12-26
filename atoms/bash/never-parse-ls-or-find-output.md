---
number: 10
id: bash/never-parse-ls-or-find-output
title: Never use printed file names as a list
kind: rule
summary: Loop over files with a glob, or with `find -print0` and `read -d ''`; never over the output of `ls` or `find`.
scope: stack
applies_to: [bash]
tags: [files, loops]
params: {}
requires: []
conflicts: []
related:
  - bash/quote-expansions-and-build-lists-in-arrays
  - bash/read-every-line-and-keep-the-loop-in-this-shell
enforced_by: []
status: draft
---

## Rule

- For files in one folder, use a glob, and skip the case with no match:

```bash
for f in "$dir"/*.log; do
    [[ -e "$f" ]] || continue
    process "$f"
done
```

- For a search through a tree, separate the names with null bytes:

```bash
while IFS= read -r -d '' f; do
    process "$f"
done < <(find "$dir" -name '*.log' -print0)
```

Do not write `for f in $(ls)` or `for f in $(find ...)`.

## Why

A file name may hold spaces, line breaks and `*`. Printed as text and split again, one such name
becomes several names that do not exist, or that belong to other files.

## Notes

ShellCheck reports the common forms as SC2045 and SC2044.

## Further reading

- [Greg's Wiki, ParsingLs](https://mywiki.wooledge.org/ParsingLs): why the output of `ls` cannot be read back safely as a list of
  files.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: Do Not Parse `ls`, `find`, or Command Output as Filename Lists
  origin: unknown
  backed_by: stated
```
