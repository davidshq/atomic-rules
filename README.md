# Atomic rules

A library of small, self-contained rules for coding agents: Claude Code, Codex, Cursor, Copilot and
anything else that reads an `AGENTS.md`. Gemini CLI reads `GEMINI.md` by default; add `AGENTS.md`
to its `context.fileName` setting.

Each rule is an **atom**: one decision a project can adopt or decline on its own, with the reason
behind it and the repository it was found in. Most come from real agent setups, and many record the
failure that prompted them. You pick the atoms you want, and they are rendered into a rules file your
agents read.

New here? [START-HERE.md](START-HERE.md) is a short list of the atoms to look at first.

Beside the rules there are [commands](commands/), which you start by name, such as `/prep-for-commit`, and
[skills](skills/), which the agent starts itself when their occasion comes up.

Browse them all in [INDEX.md](INDEX.md): commands and skills first, then the rules by domain: git, testing, code, review, safety, workflow,
writing, docs, sourcing, tooling, meta (how rules are kept), and a few stacks. Its last section lists
the atoms by stack.

## What an atom looks like

```markdown
---
id: git/user-owns-the-index
title: The user owns the index
kind: rule
summary: The agent never stages, unstages or stashes; it leaves changes in the working tree and says which files to stage.
scope: personal
status: draft
---

## Rule
Never stage or unstage files, and never stash or unstash. ...

## Why
The index is where the user reviews work and decides what goes into a commit. ...

## Sources
... the repo, commit and file it came from ...
```

- **kind**: `rule` (always in mind), `command` (steps only you start), `skill` (steps the agent starts
  itself), `pattern` (how rules files are arranged), or `guard` (a hook or check that enforces a rule).
- **scope**: `universal`, `stack` (needs a certain language, tool or kind of project), `personal`
  (a matter of taste; adopt it only if it is yours), or `repo` (rests on a design decision of one repo;
  listed apart in the index).
- **status**: `draft` until the library's owner has reviewed it. All atoms are currently drafts,
  and a rendered rules file marks each one.

The full format is in
[atom-format.md](.agents/skills/extract-atomic-rules/references/atom-format.md).

## Adopting atoms into your repo

1. Add `.agents/atoms.yaml` to your repo:

   ```yaml
   library: https://github.com/davidshq/atomic-rules
   # ref: <branch, tag or commit>   optional; without it you get the latest
   atoms:
     - git/user-owns-the-index
     - review/ask-for-premises-before-judging
     - skills/verify-backup
     - id: commands/prep-for-commit                # an atom with placeholders
       params:
         changelog: CHANGELOG.md
     - id: meta/one-skills-folder-for-every-tool
       params:
         skills_dir: .agents/skills
   ```

2. Ask your agent to adopt them. It follows the
   [adopt-atoms skill](.agents/skills/adopt-atoms/SKILL.md). If your agent does not have the skill,
   tell it:

   > Read https://raw.githubusercontent.com/davidshq/atomic-rules/main/.agents/skills/adopt-atoms/SKILL.md
   > and follow it to adopt the atoms in `.agents/atoms.yaml`.

The agent checks the list (missing atoms, unfilled placeholders, required or conflicting atoms) and
writes each rule to a file of its own under `.agents/atoms/`, listed in `.agents/atoms.md`.
Each command and each skill gets a folder of its own in
`.agents/skills/`, so that its steps load only when they are needed. A command is marked so that the
agent cannot start it (`disable-model-invocation: true`). The agent
then points your `AGENTS.md` at `.agents/atoms.md`, with an `@` import for Claude Code and a sentence
for every other agent. It leaves the changes unstaged for you to review.

To update, edit the manifest or wait for the library to change, and ask again. Each render records
the library commit it came from, so the diff of `.agents/` shows exactly which rules changed.
Guards are listed for you to install by hand. The skill does not install hooks.

## Adding atoms to the library

The [extract-atomic-rules skill](.agents/skills/extract-atomic-rules/SKILL.md) reads a repository's
agent configuration: `AGENTS.md`, `CLAUDE.md`, Cursor and Copilot rules, skills, commands, hooks. It
files each reusable rule as an atom, merges rules the library already holds, and writes a report under
[sources/](sources/) of what it took and what it skipped. You can also write an atom by hand, in the
format above. After any change, run the checker. It regenerates `INDEX.md`:

```bash
pip install "pyyaml==6.0.*"    # once; the checker's style rules match this version
python3 .agents/skills/extract-atomic-rules/scripts/check_library.py . --fix
```

Contributions are welcome from anyone. See [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull
request: it covers what makes a good atom, and the licensing terms a contribution is made under.

## Layout

```
atoms/<domain>/<slug>.md    the atoms; long domains have group folders in between
commands/<slug>.md          steps you start by name, as slash commands
skills/<slug>.md            steps the agent starts itself
sources/<owner>--<repo>.md  one report per repository read
START-HERE.md               short list of the atoms to look at first, kept by hand
INDEX.md                    generated list of atoms
DELETED.md                  why each deleted atom was deleted
.agents/skills/             the skills this repo itself uses, shared by every agent (.claude/skills links here)
AGENTS.md                   instructions for agents working on this library
```

On Windows, enable Git symlinks before cloning; see the Windows setup in [AGENTS.md](AGENTS.md).

## License

- **Software** is licensed under [MIT](LICENSE-MIT): source code in any language, such as the
  skills' scripts and any code files kept beside an atom (`atoms/**/*.files/`).
- **Everything else** is licensed under [CC BY 4.0](LICENSE): the atoms, commands and skills, source reports, skills'
  instructions and documentation, including code examples inside them. You may copy and adapt it,
  including into your own rules files, with attribution. A rendered `.agents/atoms.md` carries that
  attribution in its header, for itself and the files in `.agents/atoms/`, and a rendered skill at its end.

Atoms drawn from other people's repositories restate their practices in this library's own words.
Each source report records the license of the repository it read.
