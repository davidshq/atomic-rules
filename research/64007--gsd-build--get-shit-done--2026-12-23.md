# gsd-build/get-shit-done

- repo: https://github.com/gsd-build/get-shit-done
- stars: 64,007 (2026-12-23)
- commit read: `bdcaab2c752d` (2026-05-31)
- license: MIT
- read: the start of `README.md`, about half of the verifier agent, and the start of the references on
  verification, checkpoints and gates. Not read: the commands and the other agents.
- note: archived; work continues in [open-gsd/gsd-core](https://github.com/open-gsd/gsd-core) (12,533
  stars), which was not read.

## What it is

A system that takes a project through phases: discuss, plan, execute, verify. State lives in files, and each
step runs in a fresh agent so that no context grows too long.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| State in files, so that a new session can go on | [start each session from the status file](../atoms/workflow/start-each-session-from-the-status-file.md) |
| A phase is done when its goal is met | [finish the batch, not a slice](../atoms/workflow/finish-the-batch-not-a-slice.md) |
| A limit on revision rounds | [two fix rounds, then rethink](../atoms/workflow/two-fix-rounds-then-rethink.md) |
| Start the server for the user before asking them to look | [leave the dev server running](../atoms/workflow/leave-the-dev-server-running.md), [offer a signed-in view](../atoms/testing/browser/offer-a-signed-in-view-of-the-change.md) |

## Where it differs

- **A process to live in.** It decides the order of all work. Ours are rules that fit into any order.
- **Built on subagents.** Nearly every step starts one, where ours need permission.

## What we might learn

1. **Finished tasks are not a reached goal.** The verifier starts from what must be true for the user and
   works backwards. A summary by the agent that did the work does not count as evidence.
2. **Four levels of "it is there".** The file exists; it has real content; something uses it; it works with
   real data. Agents often stop at the first two, with a stub that nothing calls. It gives a "done" check
   something concrete to go through, and we have nothing like it.
3. **A plan may add criteria, never drop them.** What the roadmap promised still holds if the plan forgot
   it.
4. **Collect the checks that need a person.** Each stop costs the user a return to the subject, so the agent
   does all it can by itself and asks for the rest once, at the end of a phase.

## What not to take

- The automatic mode, which approves the checks meant for a person.
- The size of the system, for a project that one person can keep in mind.
