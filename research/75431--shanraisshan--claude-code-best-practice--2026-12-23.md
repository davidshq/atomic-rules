# shanraisshan/claude-code-best-practice

- repo: https://github.com/shanraisshan/claude-code-best-practice
- stars: 75,431 (2026-12-23)
- commit read: `dbe0183e0a6a` (2026-12-23)
- license: MIT
- read: the 84 tips in `README.md` and most of `CLAUDE.md`. Not read: the reports, the longer guides and the
  example workflows.

## What it is

A collection of tips for Claude Code, most of them quoted from the people who build it and from known users.
Each tip links to the post it came from. Around the list are examples of commands, skills, hooks and
subagents.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Put a rule where it loads when needed; keep `CLAUDE.md` under 200 lines | [place each convention by when it must fire](../atoms/meta/place-each-convention-by-when-it-must-fire.md) |
| Use a setting, not a sentence, for what must always hold | [enforce a rule that text did not hold](../atoms/meta/enforce-a-rule-that-text-did-not-hold.md) |
| A half-finished migration misleads the model | [no drip conversions](../atoms/code/refactoring/no-drip-conversions.md) |
| A new task gets a new session | [start each session from the status file](../atoms/workflow/start-each-session-from-the-status-file.md) |
| Small pull requests | [small pull requests that stand alone](../atoms/git/small-pull-requests-that-stand-alone.md) |

## Where it differs

- **One tool.** Many tips are about features of Claude Code, and will date quickly. Ours are neutral on
  purpose.
- **Sourced, but seldom explained.** A tip names who said it. Ours names the repo and gives the reason.
- **Not a rule set.** Nothing there is meant to be loaded by an agent as it stands.

## What we might learn

1. **"Run the tests" must work at the first try.** If a new session cannot build and test from the rules
   file alone, the file lacks something. It is a cheap test of a setup, and an agent can run it.
2. **A list of traps in every skill.** A section of known mistakes, added to each time the agent makes one,
   is called the most valuable part of a skill. Ours have no fixed place for this.
3. **Measure which skills get used.** A hook logs each use. Skills that never load, or load too often, need
   a new description. We cannot say which of our atoms matter in practice.
4. **Go back instead of correcting.** After a wrong turn, returning to the point before it leaves less
   confusion in the context than another correction. [Undo a fix that did not
   help](../atoms/workflow/undo-a-fix-that-did-not-help.md) does this for code, not for the conversation.

## What not to take

- Tips tied to one version's commands or settings. An atom on them would be wrong within months.
