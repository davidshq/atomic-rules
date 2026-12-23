# DietrichGebert/ponytail

- repo: https://github.com/DietrichGebert/ponytail
- stars: 218,829 (2026-12-23)
- commit read: `c01848810e99` (2026-12-14)
- license: MIT
- read: `AGENTS.md`, the skills `ponytail`, `ponytail-review` and `ponytail-debt`, the benchmark overview
  and parts of the README. Not read: the task-to-PR, audit and usage-tracking skills, and the full benchmark
  report.

## What it is

One idea, "the lazy senior developer", as an always-on skill: write only what the task needs. It comes with
a review, a whole-repo audit, a list of shortcuts taken, and three levels of strictness.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Skip what nobody asked for | [build the smallest thing](../atoms/code/build-the-smallest-thing-that-meets-the-request.md), [no unrequested hardening](../atoms/workflow/no-unrequested-hardening.md) |
| Use the helper that is already there | [reuse the helper that already exists](../atoms/code/reuse-the-helper-that-exists.md) |
| No finding without a concrete case | [verify a finding before reporting it](../atoms/review/verify-a-finding-before-reporting-or-fixing-it.md) |
| A review lists findings and changes no code | [a review request means report and stop](../atoms/review/a-review-request-means-report-and-stop.md) |
| List every place the change must reach | [list what a change touches first](../atoms/workflow/list-what-a-change-touches-first.md) |

## Where it differs

- **An ordered list, not a principle.** Not needed, already here, standard library, installed dependency,
  one line, minimum code: the agent takes the first that works. Our atoms hold the ends of that list, not
  its middle.
- **It names what may never be cut**: validation at trust boundaries, handling that prevents data loss,
  security, accessibility.
- **It publishes measurements.** Its own benchmark, 39 tasks with 5 runs each, reports 53% fewer lines and
  26% lower cost with hidden checks passing at 97% against 96%. These are the author's own numbers. The page
  also links two outside runs. One found less handling of everyday bad input on 5 of 24 tasks; the other
  found higher cost on large tasks.

## What we might learn

1. **Standard library, then platform, then an installed dependency, then new code.** We have rules for
   [checking a dependency before adding
   it](../atoms/sourcing/check-maintenance-before-adding-a-dependency.md), but none that says to look for a
   built-in first. The clearest missing rule in this repo.
2. **A shortcut names its limit.** A comment in a fixed form, `shortcut: <the limit>, <when to upgrade>`,
   and a command that lists them all and flags those without a trigger. We [keep deferred bets with their
   flip criteria](../atoms/docs/keep-a-monitor-for-worth-list.md) in a document; this puts the same thing
   beside the code, where it can be searched.
3. **Fix the shared function, not the caller that complained.** Before editing, search for every caller of
   the function. Our [reading rule](../atoms/code/read-the-definition-before-using-it.md) asks for this only
   when a signature changes.
4. **Compare with and without.** Same agent, same tasks, rule on and off, and count what is left behind. It
   is the most complete example here of measuring a rule.
5. **Correct a claim in public.** The page says that an earlier, larger number overstated the gain, and
   links the issue that showed it.

## What not to take

- The persona. The rules work without it, and an atom has to read well in anyone's rules file.
- Closing every reply with what was skipped. Useful after code, noise after a question.
