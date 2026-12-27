# mcollina/skills

- repo: https://github.com/mcollina/skills
- stars: 2,005 (2026-12-23)
- commit read: `80b0da77af6e` (2026-12-21)
- license: MIT
- author: Matteo Collina, of the Node.js technical steering committee, author of Fastify and Pino
- read: `init` and `skill-optimizer` in full, most of the Node skill, and the start of ten of its rule
  files. Not read: the other skills.

## What it is

Skills on Node.js by one of its maintainers, with rule files on errors, streams, shutdown, caching and stuck
processes. Two more are about instructions themselves.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Close cleanly when told to stop | [shut down cleanly on a signal](../atoms/code/concurrency/graceful-shutdown.md) |
| Wait on a condition, not on time | [wait on state and freeze the clock](../atoms/testing/writing-tests/wait-on-state-and-freeze-the-clock.md) |
| Errors keep their cause | [errors keep their cause](../atoms/code/errors/errors-keep-their-cause-and-are-never-swallowed.md) |
| Only what must always be known goes into `AGENTS.md` | [place each convention by when it must fire](../atoms/meta/place-each-convention-by-when-it-must-fire.md) |
| Settings are read and checked in one place | [read settings through one module](../atoms/code/input-and-config/read-settings-through-one-module.md) |

## Where it differs

- **Depth in one runtime.** We have no Node domain, only general atoms that apply to it.
- **The rules file is treated as temporary.** Each line marks something in the repo that confuses an agent.
  The better repair is in the repo, and then the line goes.

## What we might learn

1. **The test of discovery.** A line belongs in `AGENTS.md` only if an agent could not find it out from the
   repo, and if no tool enforces it already. Everything else is cost. Applied to this repo, it would shorten
   the file. It is the clearest rule on this subject that we read.
2. **Measure with and without.** `skill-optimizer` compares both, watches for tasks that got worse, and
   prefers a few strong rules to many.
3. **Find what keeps a process alive.** A test run that never ends is a common trap for an agent. We have [a
   timeout](../atoms/testing/running/every-test-run-has-a-timeout.md), but no way to the cause.
4. **Streams and back pressure.** Use `pipeline`, and do not read faster than the other side can write. It
   is a gap in our code domain.

## What not to take

- The author's own packages as the general answer. Several rules recommend them; they are good, and still a
  choice.
