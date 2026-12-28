---
number: 520
id: testing/run-the-tests-first
title: Run the tests before the first change
kind: rule
summary: Before the first edit of a task, run the tests that cover the code and note what already fails, so that later failures can be told apart.
scope: universal
applies_to: []
tags: [test-runs, regressions]
params: {}
requires: []
conflicts: []
related:
  - testing/large-runs-at-the-end
  - testing/verify-the-test-environment
  - testing/check-the-old-version-first
enforced_by: []
status: draft
---

## Rule

Before your first edit in a task that changes code, run the tests that cover the code you will change. Run
the whole suite if it is quick.

- Check first that the tests are safe to run here, and do not touch real data.
- Note what fails and what is skipped before you change anything. If something fails, tell the user, and
  do not fix it unless they ask. If it is in the code you will change, ask whether to go on.
- If nothing covers that code, or the tests cannot run, say so before you start.

Skip this when a run on the same code is at hand, such as a CI run of this commit with no local changes, or
when the change cannot affect a test, such as a fix to a comment.

## Why

A test that is red after your change may have been red before it. Without the earlier result, you either
hunt for a bug that you did not cause, or call your own bug an old one. The run also shows how the tests are
started, and that they work here, before anything depends on them.

## Further reading

- [First run the tests](https://simonwillison.net/guides/agentic-engineering-patterns/first-run-the-tests/): the
  run makes the agent find out how the tests work, hints at the size of the project, and makes it more likely
  to add tests.

## In other rule sets

- [simonwillison/agentic-engineering-patterns](https://simonwillison.net/guides/agentic-engineering-patterns/first-run-the-tests/):
  "First run the tests"

## Sources

```yaml
- repo: obra/superpowers
  commit: 522986dabe61
  path: skills/using-git-worktrees/SKILL.md
  locator: 'Step 3: Verify Clean Baseline'
  origin: unknown
  backed_by: stated
```
