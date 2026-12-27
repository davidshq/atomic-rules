# Simon Willison: Agentic Engineering Patterns

- guide: https://simonwillison.net/guides/agentic-engineering-patterns/
- read on: 2026-12-23
- license: none stated
- author: Simon Willison, co-creator of Django
- read: five of the 16 chapters, as a summary made by a fetching tool: on anti-patterns, running the tests
  first, red/green development, manual testing and better code. Not read: the other eleven.
- note: a guide on the web, not a repo, so it has no stars or commit.

## What it is

A guide for developers on working with coding agents. Each chapter describes one habit and why it works. It
is written for people, not to be loaded by an agent.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| See a new test fail | [prove a new check can fail](../atoms/testing/writing-tests/prove-a-new-check-can-fail.md) |
| Small pull requests, with evidence that it works | [small pull requests](../atoms/git/small-pull-requests-that-stand-alone.md), [prove interface changes with screenshots](../atoms/testing/browser/prove-ui-changes-with-screenshots.md) |
| Report only what was really run | [record only the coverage actually run](../atoms/testing/manual/record-only-the-coverage-actually-run.md) |
| Check descriptions that an agent wrote | [read the diff before describing it](../atoms/git/read-the-diff-before-describing-it.md) |

## Where it differs

- **The same form, for another reader.** One idea a page, with its reason. An atom instructs the agent; a
  pattern teaches the person.
- **It relies on what models know.** Two or three words, such as "red/green TDD", replace a page of rules.

## What we might learn

1. **Run the tests before the first change.** The agent learns how to run them and how large the project is,
   and it knows what was red before. A search of our 91 testing atoms found nothing that says so. It is one
   sentence, with a large effect.
2. **Use the short name if the model knows it.** Some of our longer atoms explain a practice that has a
   well-known name. A name and the local difference may be enough.
3. **Tests that pass do not show that it works.** The agent also starts the program and tries it, by script,
   `curl` or browser.
4. **Let a tool record the evidence.** Showboat puts real commands and their output into a document, so that
   the agent cannot write down a result that it did not see.
5. **Do not hand others what you have not reviewed.** It moves the work to the reviewer. It is a rule for
   people, and we have none of those.

## What not to take

- Its text. No license is stated, so only the ideas can be used, with a link.
