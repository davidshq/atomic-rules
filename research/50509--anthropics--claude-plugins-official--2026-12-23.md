# anthropics/claude-plugins-official

- repo: https://github.com/anthropics/claude-plugins-official
- stars: 50,509 (2026-12-23)
- commit read: `c9308d8f85c0` (2026-12-18)
- license: Apache-2.0
- read: the command of `code-review`, most of `feature-dev`, three agents of `pr-review-toolkit` and the
  start of the skill for keeping `CLAUDE.md`. Not read: the other plugins, of which many are connections to
  outside products.

## What it is

Anthropic's directory of plugins for Claude Code. The part that matters here is a handful about development:
reviewing a pull request, building a feature in stages, and keeping the rules file in order.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Validate each issue before reporting it | [verify a finding first](../atoms/review/verify-a-finding-before-reporting-or-fixing-it.md) |
| An error is never swallowed | [errors keep their cause](../atoms/code/errors/errors-keep-their-cause-and-are-never-swallowed.md) |
| No message of success after a failure | [no success message after a failure](../atoms/code/errors/no-success-message-after-a-failure.md) |
| Comments are checked against the code | [doc comments say what the name does not](../atoms/code/readability/doc-comments-say-what-the-name-does-not.md) |
| No mocks in production code | [no test hooks in production code](../atoms/code/design/no-test-hooks-in-production-code.md) |

## Where it differs

- **Subagents everywhere.** The review starts several at once and then one more for each finding. The advice
  would work as well in one session, more slowly.
- **Only strong findings.** Their review leaves out whatever is uncertain. Ours ranks it lower and still
  reports it.

## What we might learn

1. **A list of what not to flag.** Problems that were there before, what a linter catches, small matters of
   style, and lines where a warning is silenced on purpose. It cuts noise more than any instruction to "be
   careful". None of our review atoms has one.
2. **Quote the rule.** A finding that says a project rule was broken must quote it word for word. A reviewer
   then cannot invent one.
3. **A fallback is visible.** If the code quietly uses another source, model or default, the user is told.
   We have this for [old copies of data](../atoms/code/network/serve-the-last-good-copy-and-say-so.md), not in
   general.
4. **Two or three designs, then a choice.** `feature-dev` shows the smallest change, the cleanest design and
   a middle way before any code.

## What not to take

- The number of agents per review, without the user's consent.
