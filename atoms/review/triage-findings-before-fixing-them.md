---
number: 218
id: review/triage-findings-before-fixing-them
title: Triage a list of findings before fixing any
kind: procedure
summary: Check each review finding against the code, decide fix now, skip or backlog with a one-line reason, and end with the smallest useful follow-up.
scope: universal
applies_to: []
tags: [triage, findings]
params: {}
requires: []
conflicts: []
related:
  - review/verify-a-finding-before-reporting-or-fixing-it
  - review/rate-each-item-for-priority
  - review/a-review-request-means-report-and-stop
  - docs/keep-a-not-doing-list
enforced_by: []
status: draft
---

## Steps

Given findings from a review, an audit, pull request comments or the user:

1. Open the code each finding cites. Decide whether it is valid, partly valid or a false alarm, and
   whether this change introduced it or it was there before.
2. Decide what to do with each valid one:
   - a real bug that users can meet: fix now;
   - a stale test, or one that calls the code wrongly: fix or delete it, and do not keep two suites
     for one thing;
   - a small regression test: worth it if you are already in that test file, otherwise skip;
   - a second safeguard for something nobody has seen fail: skip until it happens;
   - an old pattern shared by many files: fix all of them or none;
   - duplication that causes no trouble today: backlog.
3. Do not add "while we are here" work, unless it blocks the change or is trivial in a file that is
   already changed.
4. Reply with a one-sentence verdict, then a table: finding, valid, fix now, why, next step.
5. Close with at most three bullets: what to do before the merge, what can wait, and what not to
   bother with.
6. If the findings came from a document in the repo, say for each whether it is done, still open or
   will not be fixed.

Do not implement anything until the user has picked.

## Why

A review lists what could be better; it does not say what is worth doing. Acting on the whole list
turns a small change into a large one, and much of that work prevents nothing.

## Variants

The source also marks weak tests with no assertions as "ignore until the behavior is implemented".

## Further reading

- [The Standard of Code Review](https://google.github.io/eng-practices/review/reviewer/standard.html): there is
  no perfect code, only better code; not every finding has to be fixed.

## Sources

```yaml
- repo: davidshq/forgetfulme
  commit: bc910a87bf96
  path: .cursor/commands/pragverify.md
  locator: whole command
  origin: unknown
  backed_by: stated
```
