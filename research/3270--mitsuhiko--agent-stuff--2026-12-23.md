# mitsuhiko/agent-stuff

- repo: https://github.com/mitsuhiko/agent-stuff
- stars: 3,270 (2026-12-23)
- commit read: `0865c849befd` (2026-09-27)
- license: Apache-2.0
- author: Armin Ronacher, author of Flask
- read: the start of `AGENTS.md`, the skills for commits, changelogs and the library of clones, the command
  `discuss`, the guidelines inside the review extension, and one intercepted command. Not read: the other
  extensions and skills.

## What it is

The personal tools of one developer for the Pi agent: extensions, a few skills and a review command. There
is little general advice in it, and the best is inside the review prompt.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| A blocked command says what to use instead | [guard messages say what to do instead](../atoms/meta/guard-messages-say-what-to-do-instead.md) |
| Python runs in the project's environment | [run Python in the project's environment](../atoms/python/run-python-in-the-projects-environment.md) |
| Errors are not swallowed; fail early | [errors keep their cause](../atoms/code/errors/errors-keep-their-cause-and-are-never-swallowed.md) |
| Clones for reading are kept in one place | [reference clones are read-only](../atoms/safety/reference-clones-are-read-only.md) |
| A commit is only a commit, with no push | [commit only on an explicit request](../atoms/git/commit-only-on-an-explicit-request.md) |

## Where it differs

- **Code before text.** What must hold is built into the tool. It agrees with [our atom on
  enforcement](../atoms/meta/enforce-a-rule-that-text-did-not-hold.md) and goes further.
- **Bound to one agent.** The extensions work only in Pi.

## What we might learn

1. **A separate section for the human.** After the findings, the review lists what is no defect but needs a
   person's eye: a migration, a new dependency, a changed lockfile, a change to sign-in, an incompatible
   interface, something destructive. We have no atom like it, and it costs a few lines.
2. **A test for a finding.** The change introduced it, it can be shown, the author would fix it if told, and
   it asks for no more rigor than the rest of the code has.
3. **Compare errors by code, never by message.** Messages change with versions and languages.
4. **Commands that answer back.** A small script named `pip`, early on the path, prints what to run instead.
   It is a guard that works for every agent tool, without hooks.
5. **Three questions a round, each with a default**, and none that the code can answer.

## What not to take

- The extensions as they are. They belong to one person's setup.
