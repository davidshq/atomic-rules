# obra/superpowers

- repo: https://github.com/obra/superpowers
- stars: 342,894 (2026-12-23)
- commit read: `522986dabe61` (2026-12-11)
- license: MIT
- read: `using-superpowers`, `verification-before-completion`, `systematic-debugging`,
  `receiving-code-review` and `writing-plans` in full; most of `writing-skills`, `brainstorming`,
  `test-driven-development` and `finishing-a-development-branch`; the session hook; part of the contributor
  rules. Not read: the subagent, worktree and plan-execution skills.

## What it is

A whole development method in 15 skills: brainstorm, write a plan, build test-first, review, finish the
branch. A hook puts the entry skill into every session, and that skill tells the agent to look for a skill
before doing anything else, even before asking a question.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Check a review comment against the code before acting on it | [verify a finding before reporting or fixing it](../atoms/review/verify-a-finding-before-reporting-or-fixing-it.md) |
| After three failed fixes, question the design | [after two rounds of fixes, stop patching](../atoms/workflow/two-fix-rounds-then-rethink.md) |
| Never delete files that were never committed | [never discard changes you did not make](../atoms/safety/never-discard-changes-you-did-not-make.md) |
| Fix the code, not the test | [never weaken a check to make it pass](../atoms/testing/diagnosis/never-weaken-a-check-to-make-it-pass.md) |
| Automate a rule that a pattern can check | [enforce by a check what a program can check](../atoms/meta/enforce-a-rule-that-text-did-not-hold.md) |

## Where it differs

- **One method, taken whole.** The skills call each other by name. An atom has to make sense alone.
- **Force instead of reasons.** "Iron laws", capital letters, and tables that answer each excuse an agent
  might give. We state the rule plainly and give a `## Why`.
- **Test-first is absolute**: code written before its test is deleted. We ask for
  [a test with new logic](../atoms/testing/what-to-test/new-logic-ships-with-its-test.md), in either order.
- **Its text is tested.** A skill is not written until an agent has been seen failing without it.

## What we might learn

1. **Test a rule before trusting it.** The method: run a tempting task without the rule; if the agent does
   not fail, there is nothing to fix. Run each wording at least five times, and read the results by hand.
   Our checker proves that an atom is well formed and that it loads. Nothing shows that any atom changes
   what an agent does.
2. **Match the form to the failure.** It reports wording tests with these results:

   | The agent... | Write |
   |---|---|
   | knows the rule and skips it under pressure | a ban, with the excuses answered |
   | complies, but the output has the wrong shape | a recipe for the right shape; a ban made it worse |
   | leaves out a required part | a slot in the template |
   | should act only in some cases | a condition it can observe |

   Its data is not in the skill, so take this as a strong hint. It could become an atom in `meta`.
3. **No claim of success without fresh evidence.** Before "done", "fixed" or "passes": name the command
   that proves it, run it now, read the exit code, then claim. We have
   [record only the coverage actually run](../atoms/testing/manual/record-only-the-coverage-actually-run.md) for
   written records, but nothing for the sentence an agent says in chat.
4. **A skill's description says when to use it, never how it works.** An agent that reads a summary of the
   steps follows the summary and skips the skill. This bears on us: adopt-atoms renders each procedure's
   summary as a skill description. The description of `scan-the-diff-for-secrets-before-committing`
   does list its steps.
5. **Contributions need a real failure.** It says it rejects 94% of pull requests, mostly from agents, and
   asks each one for the problem a person met.

## What not to take

- "If there is a 1% chance a skill applies, you must use it." It adds a step to every small request and
  leaves the agent no judgment.
- Banning all thanks and agreement in replies. That is taste, and would be a `personal` atom at most.
