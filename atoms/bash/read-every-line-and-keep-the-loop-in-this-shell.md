---
number: 13
id: bash/read-every-line-and-keep-the-loop-in-this-shell
title: Read every line, in a loop that runs in this shell
kind: rule
summary: Read lines with `while IFS= read -r line || [[ -n "$line" ]]`, and feed the loop with a redirect or `< <(command)`, not a pipe.
scope: stack
applies_to: [bash]
tags: [loops, files]
params: {}
requires: []
conflicts: []
related:
  - bash/never-parse-ls-or-find-output
enforced_by: []
status: draft
---

## Rule

```bash
while IFS= read -r line || [[ -n "$line" ]]; do
    count=$((count + 1))
done < "$file"
```

- `IFS=` keeps leading spaces, and `-r` keeps backslashes.
- `|| [[ -n "$line" ]]` keeps a last line that has no line break at its end.
- To read a command's output, write `done < <(command)`. Do not write `command | while read ...`
  when the loop sets a variable you need later.
- A command inside the loop that reads standard input, such as `ssh`, takes the remaining lines.
  Give it `< /dev/null`.

## Why

The short form loses the last line of a file without a final line break. In a pipe the loop runs in
a subshell, so its counters and flags are gone when it ends. Neither prints an error.

## Notes

The last bullet was added in extraction and checked with a command that reads standard input.

## Further reading

- [BashFAQ/001](https://mywiki.wooledge.org/BashFAQ/001): reading a file line by line, a last line without a line break, and
  commands such as `ssh` that take the loop's input.
- [Google Shell Style Guide, pipes to while](https://google.github.io/styleguide/shellguide.html#s6.8-pipes-to-while): use process substitution or
  `readarray` in preference to a pipe.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/BASH_CODING_GUIDE.md
  locator: Reading Files Line by Line; Process Substitution
  origin: unknown
  backed_by: stated
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/CODE_PATTERNS.md
  locator: 'Pattern: Read File Line by Line; Pattern: Process Substitution for Reading Function Output'
  origin: unknown
  backed_by: stated
```
