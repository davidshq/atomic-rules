# snarktank/ai-dev-tasks

- repo: https://github.com/snarktank/ai-dev-tasks
- stars: 7,796 (2026-12-23)
- commit read: `efbffaac10e6` (2025-11-05)
- license: Apache-2.0
- author: Ryan Carson, founder of Treehouse
- read: both prompts, nearly in full.

## What it is

Two prompt files. The first turns an idea into a requirements document. The second turns that document into
a list of tasks, which the agent then works through.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Ask before writing the requirements | [ask when a product choice is open](../atoms/workflow/ask-when-a-request-leaves-a-product-choice-open.md) |
| State what is not a goal | [proposals state their non-goals](../atoms/workflow/proposals-state-their-non-goals.md) |
| Work on a branch | [work on a branch](../atoms/git/fork-work-on-a-branch-push-only-when-asked.md) |
| Tick off each task as it is done | [todo files hold only open work](../atoms/docs/todo-files-hold-only-open-work.md), which removes it instead |

## Where it differs

- **Two files are the whole method.** [Spec Kit](156696--github--spec-kit--2026-12-23.md) and
  [OpenSpec](77699--Fission-AI--OpenSpec--2026-12-23.md) do the same with a program and many commands.
  For a small project this may be enough.
- **Older.** The last commit is from November 2025. The idea has lasted, and larger projects have built on
  it.

## What we might learn

1. **Questions that take four characters to answer.** Three to five questions, each with lettered options,
   so that the user can reply "1A, 2C". It works in every tool, and would suit [asking in
   chat](../atoms/tooling/agent-tools/ask-in-chat-when-the-question-tool-is-missing.md).
2. **Stop between the outline and the detail.** The agent shows the main tasks and waits for "Go" before it
   writes the subtasks. The user corrects five lines and not fifty.
3. **Write for a junior developer.** The named reader settles how much to explain, both for people and for a
   new session.

## What not to take

- A requirements document for every feature. We ask for one only [when a question is
  open](../atoms/workflow/design-docs-only-for-open-questions.md).
