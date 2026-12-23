# KentBeck/BPlusTree3

- repo: https://github.com/KentBeck/BPlusTree3
- stars: 415 (2026-12-23)
- commit read: `ca80e4d85a99` (2025-09-12)
- license: MIT
- author: Kent Beck, author of Extreme Programming Explained and Test-Driven Development by Example
- read: `rust/docs/CLAUDE.md`, `.claude/system_prompt_additions.md`, and the start of `agent.md`.
- note: the repo is a data structure, not a set of rules. It is here because its rules file shows how Beck
  makes an agent work test first.

## What it is

The rules under which an agent wrote a B+ tree in Rust and Python. A plan file lists tests. When the user
says "go", the agent takes the next one, makes it fail, makes it pass, and tidies.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| A new test fails before the code exists | [new logic ships with its test](../atoms/testing/new-logic-ships-with-its-test.md) |
| A defect gets a test that fails without the fix | [a fix lands with a test](../atoms/testing/a-fix-lands-with-a-test-that-fails-without-it.md) |
| Changes of structure apart from changes of behavior | [refactors ship as their own changes](../atoms/code/refactors-ship-as-their-own-changes.md) |
| Remove dead code at once | [delete what loses its last caller](../atoms/code/delete-what-loses-its-last-caller.md) |

## Where it differs

- **The order is fixed.** Ours asks that logic and test arrive together, and does not say which comes first.
- **The user sets the pace.** One word moves the work on by one test. Few other sets here keep the person so
  close.

## What we might learn

1. **Structure first, then behavior.** When both are needed, tidy first, in a commit of its own, with the
   tests run before and after. Our atom separates them and does not give the order.
2. **Two tests for a defect.** One fails at the public interface, as the user saw it. The other is the
   smallest that shows the cause.
3. **A plan that is a list of tests.** Each item is small, can be checked, and is either done or not.
4. **What the later file teaches.** The additions are full of capitals and absolute bans, and were written
   after a review of the agent's code. Even with good rules, some had to be made stronger later.

## What not to take

- Commits that the agent makes by itself after each step. Ours need [a
  request](../atoms/git/commit-only-on-an-explicit-request.md).
