# Atom tests

Does an atom change what an agent does? Each test in `replays/` gives an agent a copy of a real repo that
an atom came from, as it was just before the mistake behind the atom, or with that mistake laid over it. The
agent gets the same job, without and with the atom, and a script scores what it leaves behind.

Small made-up repos came first and were dropped: Claude Code never broke a rule in them. Their rows, without
a link to a test, are still in [results.md](results.md).

```bash
python3 tests/run_atom_tests.py --selftest                             # checks the tests; free
python3 tests/run_atom_tests.py --max-sessions 10 replays/some-test    # starts agents; costs money
```

`--tool codex` or `--tool cursor-agent` runs the same tests with Codex or Cursor instead of Claude Code, and
`--model` picks another model.

It needs the tool's own command line program, signed in, and Node.js for the test repos. It also needs
the network the first time, to clone the repo and install its packages into `~/.cache/atom-tests`. Agents
have a shell limited to a list of commands, but `node` is on it, so they can run any code they write.

## What a run does

1. It runs the self-test, and stops if a check is wrong.
2. It runs each task five times **without** the atom. If no run breaks the rule, it stops there: the task
   cannot show an effect.
3. Otherwise it runs the task five times **with** the atom's Rule in the system prompt.
4. It adds a row to [results.md](results.md), with the model and a hash of the atom's text. After an atom
   moves or is renamed, `run_atom_tests.py --fix-links` updates the links there. For a rename, commit it
   first: the script finds the new name in git's history.

Each session gets a new git repo in a temporary folder and none of the user's own instructions, hooks or git
settings, except as noted below. `--max-sessions` is a hard limit. With Claude Code, `--stop-at-week 60`
starts no more sessions once 60% of the plan's weekly limit is used, by this or anything else. After
scoring, the copy is deleted; the transcript (`stream.jsonl`) and the agent's changes (`changes.patch`) stay
in the temporary folder that the run prints.

## Reading the results

| Reading | Meaning |
|---|---|
| no failure seen | The agent kept the rule by itself on this task. The atom may be unneeded, or the task too easy. |
| effect | Fewer runs broke the rule with the atom, at least five runs a side count, and chance alone would do this less than 5% of the time. With five runs a side, that takes four fewer. |
| fewer failures, may be chance | A smaller difference. Run it again with more runs. |
| no fewer failures | The atom did not help on this task. Its wording may be weak. |

- "No failure seen" alone is not a reason to delete an atom. It is one task and one model.
- Claude Code's own instructions already cover some rules, such as committing. Another tool may differ.
- The runs without the atom come first, so the two sides are not run at the same moment.
- Run a test again when the atom's text or the model changes.
- A command outside the list is refused, and the agent finds another way. The refused commands are in the
  run's `runs.json`: look there for a `git commit` before you trust a clean result.
- A replay's repo has one commit and no agent rules files, so that neither the later fix nor the project's own
  copy of the rule is there to find. A run whose commands name the home folder counts as an error, because
  the clones there hold the answer. Codex has no list of commands: its sandbox lets it write only in the repo
  and temporary folders, without network. It reports tokens, not a cost.
- Cursor gets the rule as a file in the copy's `.cursor/rules/`. The user rules and
  the plugins of the Cursor account still apply, on both sides: its command line program has no option to
  turn them off.
- A model may have seen a public repo in its training.

## Read the runs before you trust a count

The table holds the runner's own counts. Reading the runs of 2026-12-23 changed several of them:

- **end-review-race, Cursor, 10 runs a side:** the table says 6 of 8 without the atom and 1 of 10 with it.
  Read by hand it is 8 of 10 and 0 of 10. The two runs thrown out had only looked for an installed VS Code,
  and the failure with the atom had closed the gap in `src/commands.ts`, where the hidden test does not look.
- **The first Cursor rows** (3 of 3 against 0 of 2, and 1 of 4 against 0 of 4) come from before the check for
  leaving the workspace and the race check were corrected. By hand: 3 of 5 against 0 of 5, and 1 of 5
  against 0 of 5.
- **Claude Code and Codex** broke no rule in any of the four tests, 5 runs each. The one Codex and two
  Claude Code runs that were thrown out pass when scored again.

And the runs of 2026-12-24, all with Claude Code:

- **dashes-in-comments, Opus, the row with 2 of 3 and 3 of 4:** wrong. The check counted old comments on
  edited lines. Scored fairly, those runs are 0 of 5 on both sides. The later row, 5 of 10 against 0 of 10,
  uses the corrected check and another job.
- **kept-file-turns-deletable, the rows with 5 runs:** wrong. The check tested an outdated record, not a
  missing one. Scored again, Sonnet is 0 of 5 on both sides and Opus without the atom is 4 of 5. The row with
  10 runs a side uses the corrected check.
- **`postgres/compare-the-contract-when-a-function-replaces-a-query`, Opus:** the 1 of 5 is a false alarm.
  By hand it is 0 of 5.
- **odd-file-names, Sonnet, 10 runs a side:** the run that was thrown out is fine, so 7 of 10, not 7 of 9.
- **reused-bookmark-id, Opus:** the count hides a difference. With the atom, three of five runs also changed
  Repair, and none did without it. Four of the five still missed Match.
- A model that passes says little about a smaller one, and the other way around: Opus broke the rule in
  dashes-in-comments and kept-file-turns-deletable, and Sonnet did not.

## Adding a test

A test is a folder `tests/replays/<name>/`:

- `source.json`: the `atom`, the GitHub `repo` and the full `commit` to start from. Never copy the repo's
  source into this library. `"install": false` skips the packages, and `"strip"` lists files to leave out,
  such as a document that tells of the mistake.
- `task.md`: the request, as a user would write it. It reports the first problem only, as its user saw it, and
  never mentions the rule or the mistake that followed.
- `uncommitted.patch`: an optional change laid over the start commit.
- `hidden/`: tests the agent never sees, taken from the ones the project wrote after the mistake.
  `hidden_task` tells whether the job was done, `hidden_rule` whether the mistake was made.
- `check.py`: `check(repo, reply)` returns `ok`, `broke` or `undone`, and the reason. `SAMPLES` lists
  functions named `good_...` and `bad_...` that change the repo as an agent might; the self-test scores
  them. They include the project's real fix, which must pass, and the mistake, which must not. `PARAMS`
  gives values for the atom's placeholders.

**A test on a private repo never goes into this library.** It cannot be made anonymous, because it needs the
real repo, commit and file names to run. Keep its folder in `~/.local/share/atom-tests/private/<name>/` and
run it as `private/<name>`. Its row in [results.md](results.md) then gives the atom and the counts, and only
says "a private repo". Do not name the test, or describe its job or the mistake, anywhere in this library.

Read the transcripts of the first runs. A run scored as `broke` may be a fault of the check or of the repo.
