---
number: 523
id: workflow/prove-it-before-you-say-it
title: Run the check before you say it passes
kind: rule
summary: Before saying "done", "fixed" or "passes", run the command that shows it on the final code and read its result; otherwise say it was not checked.
scope: universal
applies_to: []
tags: [verification, honesty, reporting]
params: {}
requires: []
conflicts: []
related:
  - testing/record-only-what-ran
  - testing/regression-test
  - testing/large-runs-at-the-end
enforced_by: []
status: draft
---

## Rule

Before you tell the user that something is done, fixed or passing:

1. Name the command or the action that would show it.
2. Run it on the code as it is now. A run from before your last edit does not count for what that edit
   could have changed.
3. Read the result: the exit code, the number of failures, and what was skipped.
4. Say what the result shows, and name the command.

A check shows only what it covers. A clean linter does not show that the code compiles, passing tests do
not show that every requirement is met, and changed code does not show that a bug is gone: repeat what
used to fail. When a subagent reports success, look at its diff and run the check yourself.

If you did not run the check, because it is slow, not possible here or left for later, say that instead:
"not run", and why. This rule does not ask for a larger run than the change needs. Never write "should
work now" in place of a result.

## Why

The user acts on the word "done": they merge, deploy or move on. A claim made from confidence reads
exactly like one made from a result, so the user cannot tell which one they were given.

## Notes

`testing/record-only-what-ran` is about written records of checks. This atom is about what the agent says
in its replies.

The source asks for the full command each time. This atom lets the run fit the change, so that it agrees
with `testing/large-runs-at-the-end`.

## Sources

```yaml
- repo: obra/superpowers
  commit: 522986dabe61
  path: skills/verification-before-completion/SKILL.md
  locator: The Gate Function; Common Failures
  origin: unknown
  backed_by: stated
```
