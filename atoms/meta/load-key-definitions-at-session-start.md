---
number: 169
id: meta/load-key-definitions-at-session-start
title: Load key definitions at the start of a session
kind: pattern
summary: When agents keep guessing the names in a few central files, have a session-start hook print those files, so that every session begins with the real ones.
scope: stack
applies_to: [claude-code]
tags: [context, hooks]
params: {}
requires: []
conflicts: []
related:
  - code/read-the-definition-before-using-it
  - meta/place-each-convention-by-when-it-must-fire
enforced_by: []
status: draft
---

## Rule

When agents repeatedly get the names in a few central files wrong, a session-start hook prints those
definitions: the whole file if it is short, otherwise the part that holds them. It prints a clear
error when a file has moved.

Keep it to the few files that nearly every task needs. The rules file names the same files, for
tools that do not run the hook and for picking up again after the context was compacted.

## Why

An agent that does not have a type in view writes the variant name it expects, and learns the real
one from a list of compile errors. Reading the definitions takes seconds.

## Seen in practice

The project counted about 30 seconds of reading against more than 10 minutes lost to wrong variant
names. Its hook prints one file whole and the first 200 to 250 lines of two others.

## Notes

The text is added to every session, so its size is a standing cost. A line range such as "the first
200 lines" goes stale when the file grows; check it when the file is reorganized.

Added in review (2026-12-23), not in the source: Claude Code shows at most 10,000 characters of a hook's
output. Past that, the agent gets a preview of up to 2,000 characters and the path of a file with the
rest. Check the size, or use one hook per file.

## Further reading

- [Hooks reference](https://code.claude.com/docs/en/hooks): the limit on output, and the `SessionStart`
  hook, which can also run after the context was compacted.

## In other rule sets

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/docs/gemini-cli-setup.md#L96) (part)

## Sources

```yaml
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: .claude/hooks/load-context.sh
  locator: whole file
  origin: unknown
  backed_by: incident
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: .claude/settings.json
  locator: hooks.SessionStart
  origin: unknown
  backed_by: stated
- repo: davidshq/QB64Fresh
  commit: 7732e84e6d4b
  path: CLAUDE.md
  locator: Critical Codebase Knowledge, opening
  origin: unknown
  backed_by: incident
```
