# mattpocock/skills

- repo: https://github.com/mattpocock/skills
- stars: 356,190 (2026-12-23)
- commit read: `688f28b1fffc` (2026-12-23)
- license: MIT
- read in full: `AGENTS.md`, `SCOPE.md`, and the skills `tdd`, `diagnosing-bugs`, `grilling`,
  `grill-with-docs`, `implement`, `implement-spec`, `writing-for-agents`, `code-review`, `retro`,
  `domain-modeling`. Not read: `wayfinder`, `triage`, `to-spec`, `to-tickets`, `teach` and the
  `in-progress/` skills.

## What it is

One engineer's daily skills, 39 in all, sorted into promoted, rarely used and unfinished folders. Most are
short: `grill-me` is 22 words, because it only calls another skill. A few hold the shared vocabulary
(`writing-for-agents`, `codebase-design`), and the rest point at them.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Regression test written before the fix, watched failing | [a fix lands with a test that fails without it](../atoms/testing/a-fix-lands-with-a-test-that-fails-without-it.md) |
| `retro`: improve the agent's surroundings after a session | [record the lessons of a session](../atoms/docs/record-the-lessons-of-a-session.md) |
| A mechanical violation gets a check, not a sentence | [enforce by a check what a program can check](../atoms/meta/enforce-a-rule-that-text-did-not-hold.md) |
| `.out-of-scope/`, one file per rejected idea | [keep a list of what was decided not to change](../atoms/docs/keep-a-not-doing-list.md) |
| One source of truth for each meaning | [state each rule once](../atoms/meta/state-each-rule-once.md) |

## Where it differs

- **Skills, not rules.** The advice loads when a task calls for it. Ours is mostly always-on: 429 of 515
  atoms are of kind `rule`, and 27 are procedures.
- **Subagents are routine.** `code-review` and `implement-spec` both start them. That conflicts with [no
  subagents without permission](../atoms/workflow/no-subagents-without-permission.md), which this repo
  adopts.
- **It commits.** `implement` ends with a commit and more commits for the fixes. We [commit only on
  request](../atoms/git/commit-only-on-an-explicit-request.md).
- **It says how to write rules**, not only how to file them. `writing-for-agents` covers wording, length and
  when to split. Our `meta` atoms cover where rules live and who made them.

## What we might learn

1. **A debugging procedure that starts with a signal.** `diagnosing-bugs` refuses any theory until one
   command, already run, goes red on this exact bug. Then: shrink the case, rank three to five hypotheses
   that each predict something, change one thing at a time. We have pieces ( [undo a fix that did not
   help](../atoms/workflow/undo-a-fix-that-did-not-help.md), [reproduce a mechanism before asserting
   it](../atoms/sourcing/reproduce-a-mechanism-before-asserting-it.md)) but no procedure that joins them.
2. **Tautological tests.** An expected value computed the same way as the code can never disagree with it.
   It has to come from an independent source: a known value, a worked example, the spec. No atom of ours
   says this.
3. **The no-op test.** Does this sentence change what the agent does by default? If not, delete the whole
   sentence. We review rules for being out of date, never for being unnecessary.
4. **Say what to do, not what to avoid.** It argues that a ban puts the banned thing in view. Many of our
   titles start with "No" or "Never". This is a claim to test, not to accept: see
   [obra/superpowers](342894--obra--superpowers--2026-12-23.md), which found that it depends on the
   kind of failure.
5. **Review on two axes that are not merged.** "Follows our standards" and "does what the spec asked" are
   reported apart, so that a pass on one does not hide a failure on the other.
6. **A tag on every debug line** (`[DEBUG-a4f2]`), so that clean-up is one search. This would sharpen
   [remove debug code](../atoms/code/remove-debug-code-do-not-comment-it-out.md).

## What not to take

- `implement-spec`'s fan-out of worktrees and subagents. It suits unattended work, not a user who reviews
  each step in the index.
- The git guardrail hook as written. It searches the command text for patterns, so it would also block a
  command that only mentions `git push`. Our [guards list their
  limits](../atoms/meta/a-guard-has-tests-and-listed-limits.md); this one does not.
