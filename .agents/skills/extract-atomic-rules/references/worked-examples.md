# Worked examples

Each example is a real passage from `davidshq/qb64rust` and what extraction makes of it. Read them
for the reasoning; the outcomes are not templates.

## Contents

1. A compound rule: split it
2. A rule with its hook: a rule and a guard
3. A project instance of a general rule: parameterize
4. A rule welded to the project: lift the principle, or skip
5. A rule that reads as project trivia but hides a general one
6. A pattern
7. A personal preference
8. Vendored content: skip
9. A user's procedure
10. What a source report row looks like

## 1. A compound rule: split it

Source, `docs/rules/git.md` rule 13, "Check what is staged every time; never rely on memory of it":
it says to run `git status --short` and `git diff --cached --stat` in the same turn; that the user may
stage between turns; that `--stat` is not the change, so read `git diff --cached`; and that a commit
message body names specific behaviors.

Three directives sit under one number. Ask of each: could a project adopt this one and decline the
others?

- `git/read-the-diff-before-describing-it`: before any statement about what is staged, run the status
  commands in that turn; and a diffstat is not the change. These were two atoms at first. One needed the
  other and both apply at the same moment, so they were merged.
- `writing/commit-body-names-specifics`: about wording, not git state. It goes in another domain,
  and it will probably merge with the plain-writing atom's commit bullet.

The one incident (a vague message written from a diffstat) backs the first atom. Its entry for the
status commands is `backed_by: stated`.

## 2. A rule with its hook: a rule and a guard

Source, `AGENTS.md` human rule 1 ("Never stage or unstage files, stash or unstash", with "Enforced by
a hook"), `.claude/settings.json`, and `tools/hooks/guard_tool.py`.

- `git/user-owns-the-index` (`rule`): the agent leaves changes in the working tree and says which
  files to stage. It may ask to run one staging command; a yes covers that command only.
  `enforced_by: [git/ask-before-index-commands]`.
- `git/ask-before-index-commands` (`guard`, `applies_to: [claude-code]`): a PreToolUse hook on shell
  tools that answers "ask" for `git add`, `git stash`, `git reset`, `git restore --staged`,
  `git rm --cached`, `git commit -a`. The hook's README lists its known limits (a `grep "git add"`
  is asked about too); those go in `## Notes`, because an adopter needs them.
- `git/rename-tracked-files-with-git-mv` (`rule`): the "one exception" is a rule of its own.

A second insight from the same source is a `pattern`: the hook's README says it "exists because rule
text was not followed". That is `meta/enforce-a-rule-that-text-did-not-hold`: when a written rule is
broken more than once, move it into a hook.

## 3. A project instance of a general rule: parameterize

Source, `docs/rules/testing.md`: "Large runs go in the suites VM, not on the host ... A large run is a
whole suite, a whole verification family, or more than about 20 programs."

The VM's name and the threshold are this project's. The rule under them is general:
`testing/heavy-runs-off-the-workstation`, with `params: {heavy_run: "what counts as a heavy run
here", runner: "where heavy runs go"}`. The payload reads "Run {{heavy_run}} on {{runner}}, not on the
machine the user is working at", and `## Variants` gives the source's values as an example.

## 4. A rule welded to the project: lift the principle, or skip

Source, `AGENTS.md` working rule 20: "New functionality is not held to QB64pe compatibility", with the
user's words: "you are annoying about this always pushing QB64pe compatibility for new functionality".

As written, this is a project decision. Is there a rule under it? Yes, a narrow one: once the user has
ruled a consideration out of scope, the agent stops counting it as a cost in studies, reviews and
replies. That is `workflow/a-ruled-out-concern-stays-out`. If no such principle can be stated
without becoming a platitude, record the rule as `skipped: project decision` in the source report.

Compare working rule 22 ("where this project's own runtime code goes"): pure layout of one codebase.
Skip it.

## 5. A rule that reads as project trivia but hides a general one

Source, `docs/rules/testing.md`: "Never run a program on the host that can make Windows ask the user
something", about firewall prompts, and "The hidden desktop does not hide `SHELL`", about console
windows flashing on the user's screen for two and a half hours.

Both are one general rule with two Windows instances: `safety/no-runs-that-interrupt-the-user`, "do
not start a run on the user's machine that can raise a dialog, open a window or steal focus; check
with one case first". The Windows firewall detail becomes a `## Variants` entry, or a `stack` atom of
its own if it is long enough to be useful to a Windows adopter.

## 6. A pattern

Source, `CLAUDE.md` (three lines: "The project rules are in `AGENTS.md`, which Claude Code loads by
this import: `@AGENTS.md`") and the `@docs/rules/<name>.md` lines in `AGENTS.md`.

Nothing here tells an agent how to behave. It is how the rules are arranged:
`meta/one-rules-file-imported-per-tool` (keep the rules in the cross-tool file, and let each tool's
own file import it) and `meta/topic-files-imported-by-the-root` (move a long topic to its own file,
keep a one-line pointer with the import).

Other patterns in this repo, each visible only by reading across many rules:

- every rule records who made it and when (`(user, 2026-11-09)`), and an agent-written rule says so;
- a rule carries a `*Why:*` with the incident that prompted it;
- nothing is kept in the agent's memory only.

Look for patterns after the rules are done. They show up as what the rules have in common.

## 7. A personal preference

Source, `docs/rules/writing.md` rule 9, "American English spelling in new text".

A careful person could choose British spelling. `scope: personal`, with `params: {variety: "the
spelling variety"}`. The transferable part is the scoping, which is worth keeping in the payload:
new text only, existing text is not swept, copied text keeps its own spelling.

## 8. Vendored content: skip

The inventory shows six skills with `author: openspec; generatedBy: "1.14.0"` and six commands that
are near-duplicates of them. They are OpenSpec's output, not this repo's practice. Write no atoms from
them. The source report gets one row: `skipped: vendored (OpenSpec 1.14.0)`.

What *is* the owner's is `docs/rules/openspec.md`: when a change deserves a design document and when
to build directly. That generalizes to `workflow/design-docs-only-for-open-questions`.

## 9. A user's procedure

Source, `.claude/skills/release/SKILL.md`, eight ordered sections for a merge into `main`.

Most steps name this project's files. Do not make one `command` or `skill` atom out of the whole skill: it
would be a template nobody can adopt. Take the steps that carry a lesson:

- "Ask which version the merge brings, first, before anything else", with its incident (a version
  left at 0.3.0 because the plan put the bump late): `workflow/settle-the-version-before-the-merge`.
- "Search the documents for text that names the coming version": a bullet in the same atom.

The rest is `skipped: project procedure` in the report.

## 10. What a source report row looks like

```markdown
| source | disposition | atom | note |
|---|---|---|---|
| docs/rules/git.md rule 13 | split | git/read-the-diff-before-describing-it, writing/commit-body-names-specifics | |
| docs/rules/git.md rule 12 | new | git/new-branch-tracks-itself | no reason given in source |
| AGENTS.md working rule 22 | skipped | | project layout |
| .claude/skills/openspec-*/ (6), .claude/commands/opsx/ (6) | skipped | | vendored (OpenSpec 1.14.0) |
| AGENTS.md human rule 3 | merged | git/no-agent-attribution | second source for an existing atom |
```
