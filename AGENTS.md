# Atomic rules

A library of **atoms**: small, self-contained best practices for working with coding agents, each
one adoptable alone, each with its reason and the repo it came from.

```
atoms/<domain>/<slug>.md      one atom each
sources/<owner>--<repo>.md    one report per source repo: what was read, what became of each rule
INDEX.md                      generated; never edit by hand
.agents/skills/               the library's skills, shared by every agent tool
.agents/atoms.yaml            the atoms this repo itself adopts
.agents/atoms.md              those atoms, rendered; never edit by hand
```

## Adopted rules

Follow the rules in `.agents/atoms.md` as well as this file.

@.agents/atoms.md

## Rules for this repo

- **Extracting rules from a repo or a file** follows
  `.agents/skills/extract-atomic-rules/SKILL.md`. If your tool does not load skills on its own,
  read that file and follow it.
- **Adopting atoms into a repo, or updating them**, follows `.agents/skills/adopt-atoms/SKILL.md`.
  It applies to this repo as well: change `.agents/atoms.yaml` and render again, never write a rule
  straight into this file or into `.agents/atoms.md`.
- **The atom format and the house style** (wording, layout, terms) are in
  `.agents/skills/extract-atomic-rules/references/atom-format.md`. It is the one home for the library's
  standards: when the owner settles a new one, write it there. New atoms start as `status: draft`;
  only the library's owner marks one `reviewed`.
- **After any change under `atoms/` or `sources/`**, run the checker and fix every error:

  ```bash
  python3 .agents/skills/extract-atomic-rules/scripts/check_library.py . --fix
  ```

  It also rewrites `INDEX.md`.
- **Keep this repo tool-neutral.** Rules live in this file and in `.agents/atoms.md`, and skills
  live in `.agents/skills/`. A tool that needs its own path gets a symlink or a one-line import,
  never a copy and never a rule of its own (see `atoms/meta/one-skills-folder-for-every-tool.md` and
  `atoms/meta/one-rules-file-imported-per-tool.md`). Name a specific tool in an instruction only
  where a step really differs between tools.

## Windows setup

`.claude/skills` is a symlink to `.agents/skills`, because Claude Code finds skills only under
`.claude/`. Git for Windows checks symlinks out as small text files unless they are turned on, and
Claude Code then finds no skills, without an error. Other tools read `.agents/skills` directly and
are not affected.

Before cloning:

1. Turn on Developer Mode (Settings -> System -> For developers), or run Git as an administrator.
2. Run `git config --global core.symlinks true`.

To repair a clone made without that setting: run step 2, delete the `.claude/skills` file, then run
`git checkout -- .claude/skills`. `.claude/skills` should now be a link that opens onto the skill
folders in `.agents/skills/`.
