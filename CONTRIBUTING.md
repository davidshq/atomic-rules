# Contributing

Thank you for adding to the library. A new atom, a second source for an existing one, a sharper
reason, or a fix to a wrong rule are all welcome.

## What makes a good atom

The format and the house style are in
[atom-format.md](.agents/skills/extract-atomic-rules/references/atom-format.md).
In short:

- **One decision per atom.** If a project could adopt one part and decline another, they are two
  atoms.
- **It stands alone.** Pasted into another project's rules file, it makes sense with nothing else.
- **It can be broken.** It says when it applies and what to do. A rule no agent could disobey ("test
  appropriately") tells nobody anything.
- **It carries its reason**, and the failure that prompted it if there was one.
- **It names its source**: the repository, commit and file it came from, under `## Sources`. A rule of
  your own uses `repo: local`, `commit: none`.
- **New atoms are `status: draft`.** Only the library's owner marks an atom `reviewed`.

Before adding an atom, search [INDEX.md](INDEX.md), `atoms/`, `commands/` and `skills/` for the same decision. If it is
already there, add your source to that atom instead of writing a second one. If yours reaches the
opposite conclusion, add it and list each atom in the other's `conflicts`.

If you use an agent, the [extract-atomic-rules skill](.agents/skills/extract-atomic-rules/SKILL.md)
does all of this for a repository's agent files, and writes the report under `sources/`.

Keep private things out: no personal names, e-mail addresses, home folders or keys. Restate other
people's rules in your own words, and copy code only where its license allows.

## Before opening a pull request

```bash
pip install "pyyaml==6.0.*"    # once; the checker's style rules match this version
python3 .agents/skills/extract-atomic-rules/scripts/check_library.py . --fix
```

`--fix` puts each atom's frontmatter and sources into the library's one style. Fix every error it reports, and
commit the regenerated `INDEX.md` with your change. A GitHub check runs the same checker on every
pull request, and fails if an atom has an error or `INDEX.md` is out of date.

## Licensing

Your contribution is licensed under the license of the files it touches. Source code is under
[MIT](LICENSE-MIT); everything else is under [CC BY 4.0](LICENSE). See the README for the split.

The library may move to other open licenses in the future. So by contributing, you also grant the
library's maintainer the right to distribute your contribution under any license approved by the Open
Source Initiative or published by Creative Commons. You keep the copyright in your contribution.

By opening a pull request, you confirm that you agree to these terms, and that you have the right to
contribute the work under them.
