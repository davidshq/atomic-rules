# The atom format

An atom is one markdown file: `atoms/<domain>/<slug>.md`, or `atoms/<domain>/<group>/<slug>.md` in a
domain that is split into [groups](#groups). Its `id` is `<domain>/<slug>` either way. Two kinds have a
flat folder of their own beside `atoms/`: `commands/<slug>.md` and `skills/<slug>.md`. Their ids are
`commands/<slug>` and `skills/<slug>`; everything else here holds for them too.
`scripts/check_library.py` checks the format, and the part of the house style that a program can
check, and writes `INDEX.md`. The rest of the house style is for whoever writes or reviews an atom.

## Template

````markdown
---
number: 153
id: git/read-the-diff-first
title: Read the diff before describing it
kind: rule
summary: Write a commit message or review from the diff's content, never from file names or a diffstat.
scope: universal
applies_to: []
tags: [commit-messages, review]
params: {}
requires: []
conflicts: []
related:
  - writing/commit-messages-say-what-and-why
enforced_by: []
status: draft
---

## Rule

Before writing a commit message or reviewing staged changes, read the diff itself
(`git diff --cached`, in pieces if it is long). A diffstat lists files and line
counts only. If the diff is too long to read in full, say which parts were read.

## Why

A message written from file names says "update specs". The diff says which
behaviors changed, and that is what the reader of the log needs.

## Seen in practice

A message for 8 staged spec files was written from the diffstat alone and came
out vague. The diff held a list of specific measured behaviors.

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: docs/rules/git.md
  locator: rule 13, fourth bullet
  origin: user
  backed_by: incident
  date: 2026-11-09
```
````

## Frontmatter

Every atom writes its frontmatter in the one style the template shows. The fields come in the order
of the table below. The lists of atom ids (`requires`, `conflicts`, `related`, `enforced_by`) are
indented blocks with one id per row, so that adding a link changes one line. Other lists of plain values
go on one line (`tags: [a, b]`), or as an indented block when that line would pass 120 characters. An
empty list is `[]`. `params` is an indented block. Dates are
unquoted, and strings are quoted only where YAML needs it. The checker reports any other style as an
error, and `check_library.py <root> --fix` rewrites it without touching the body's prose. Write it as you
like, then run `--fix`.

| field | required | meaning |
|---|---|---|
| `number` | yes | The atom's permanent number. Leave it out of a new atom: `--fix` fills in the next one from `atoms/next-number`. Never change it or give it to another atom, not even after its atom is deleted. |
| `id` | yes | `<domain>/<slug>`, as in the path but without the group. Lowercase words joined by hyphens. Keep the slug short, and use the rule's popular name when it has one (`code/dry`). The slug of a command or a skill is the name a person types: one to three words (`commands/prep-for-commit`). |
| `title` | yes | The rule in one short phrase, as an imperative ("Read the diff before describing it") or a statement ("The user owns the index"). Sentence case, no final period. When the rule is a well-known principle, start with its popular name and a colon ("YAGNI: build only what the request needs"). If the name is broader than the rule, use a tag instead, or let it lead the title when the rest of the title narrows it to the rule ("Least privilege: extensions ask for the fewest permissions"). |
| `kind` | yes | `rule`, `guard`, `command`, `skill` or `pattern` (below). |
| `summary` | yes | One sentence with a final period, under 160 characters. It is the index line, and what a reader uses to decide whether to open the atom. |
| `scope` | yes | `universal`, `stack`, `personal` or `repo` (below). |
| `applies_to` | when `scope: stack` | What it needs: a language, an OS, a tool, or a kind of project. Examples: `[rust]`, `[windows]`, `[claude-code]`, `[browser-extension]`. Node.js is `nodejs`, never `node`. |
| `tags` | no | Words for searching. Use a tag the library already has before making a new one, and never the atom's own domain. A command or a skill has its topic, such as `git`, as its first tag. |
| `params` | no | A mapping of placeholder name to what it stands for, as a phrase with no capital and no final period ("the path of the decision log"). Every `{{name}}` in the body is listed here. |
| `requires` | no | Atoms this one makes no sense without. |
| `conflicts` | no | Atoms that cannot be adopted together with this one. |
| `related` | no | Atoms a reader of this one may also want. |
| `enforced_by` | no | `guard` atoms that enforce this rule. |
| `status` | yes | `draft` until the library's owner has read it, then `reviewed`. Extraction always writes `draft`. |

### `kind`

| kind | what it is | payload section |
|---|---|---|
| `rule` | Guidance an agent keeps in mind all the time. It belongs in an instructions file. | `## Rule` |
| `guard` | A mechanical check: a hook, a permission, a CI step. It refuses or asks; it does not persuade. | `## Check` |
| `command` | Ordered steps that the user starts by name, as a slash command. The agent never starts one. | `## Steps` |
| `skill` | Ordered steps that the agent starts itself when their occasion comes up. | `## Steps` |
| `pattern` | A way of arranging the rules themselves: how files import each other, how a rule records who made it. | `## Rule` |

To choose between `command` and `skill`, ask who notices that it is time. If the steps begin "When the
user asks ...", or the user wants to control when they run (preparing a commit, promoting to production),
it is a command. If the agent has to notice the occasion in the middle of other work (a scan for secrets
before finishing), it is a skill. A procedure that was a slash command in its source stays a command. The
folder decides: adopt-atoms renders a command so that the agent cannot start it.

Every atom also has `## Why` and, as its last section, `## Sources`. `## Seen in practice`, `## Variants`,
`## Notes`, `## Further reading` and `## In other rule sets` are optional and come between them, in that
order. There are no other sections.

### `scope`

- `universal`: any project, on any stack, could meet the situation the rule is about. When that
  situation is a special one, the rule and the summary open with it ("When ..."). Git is
  assumed: an atom that needs only git is `universal`, and `git` is never listed in `applies_to`.
- `stack`: holds only with a certain language, OS or tool, or in a certain kind of project, such as a
  browser extension or a scraper. Name it in `applies_to`. Because `applies_to` is there for finding
  atoms, name a kind of project only when several atoms share it. Otherwise the atom is `universal`
  and opens with "When ...".
- `personal`: a matter of taste that another careful person could decide the other way (a spelling
  convention, a tone). It is kept so that a profile can pick it, never so that it is pressed on anyone.
- `repo`: rests on a design decision that one repo made, and that another project would have to make
  first. The repo is the one in `sources`; `applies_to` may still name a stack. `INDEX.md` lists these
  atoms apart, by repo. That only one repo has a rule is not enough. A practice that other projects
  could reasonably take up is not `repo`, even if they would have to set something up first. When a second
  repo is added as a source, consider `universal` or `stack`.

### `## Sources`

The section holds one `yaml` code block and nothing else: a list with one entry per place the rule was
found. It is required. It sits at the end, not in the frontmatter, so that the rule comes near the top of
the file. Its style is the frontmatter's, and `--fix` rewrites it the same way.

| field | required | meaning |
|---|---|---|
| `repo` | yes | `owner/name`. |
| `commit` | yes | The commit that was read, 12 characters or more. |
| `path` | yes | The file, relative to the repo's root. |
| `locator` | no | Where in the file: a rule number, a heading, a line range. |
| `origin` | yes | Who made the rule: `user` (a person ruled it), `agent` (an agent wrote it and nobody is recorded as approving it), `vendored` (it came with a tool), `unknown`. |
| `backed_by` | yes | `incident` when the source names a failure the rule answers, `stated` otherwise. |
| `date` | no | The date the source gives for the rule. |

A second repo that holds the same rule adds an entry here. It does not make a second atom. The number of
distinct repos is how well attested the atom is, and the index shows it.

## The payload

Write the payload so that it can be pasted into another project's instructions file and make sense
there with nothing else. That means:

- no rule numbers, study numbers or names from the source repo;
- no "as above" and no pointing at another atom from inside the payload (use `requires`). One exception:
  a rule that says when to run a `skill` names it by the last part of its id, and lists it in `requires`.
  A rule never tells the agent to run a `command`;
- imperative, specific, and with the trigger stated: *when* does this apply;
- every limit that decides whether or how the rule applies, such as a case where it does not hold. Adopters
  never get `## Notes`. When the limit decides whether to adopt the atom at all, the summary says it too;
- a `{{placeholder}}` wherever an adopter must fill in their own value, each one listed in `params`.

The other sections each hold one thing:

- `## Why`: the general reason, true for any adopter. The adopt-atoms skill renders it into other
  repos together with the payload, so what happened in the source does not belong here.
- `## Seen in practice`: the incident that prompted the rule, or how the source applies it, retold
  without names, quotes or project nouns unless they are needed to understand it.
- `## Variants`: the source's value for a placeholder, or another source's different form of the rule.
- `## Notes`: background on the limits that the payload states, relations to other atoms, why an
  atom is `personal`, and what a review changed.
- `## Further reading`: links to trustworthy pages that explain why the rule is good, or that argue
  against it: official documentation, a standard, a well-known style guide. One list item per page:
  `- [title](https://...): what the page says about the rule.` Link only a page that was read and
  that supports what the item says. Leave the section out when there is none.
- `## In other rule sets`: other people's published rule sets, compared in `research/`, that hold the same
  rule. They are not sources: the atom was not taken from them, and the index does not count them. One list
  item per set, the same rule first, then parts, then opposites, each in alphabetical order:
  - `- [owner/repo](https://...): "quote"`: the same rule, perhaps narrower or for another reason;
  - `- [owner/repo](https://...) (part): "quote"`: only one piece of the rule, or the rule for one tool;
  - `- [owner/repo](https://...) (opposite): what it says instead.`

  Each match shows its evidence:
  - The quote is the set's own words, as few as show the match. Leave out link addresses and bold marks,
    write `'` for a double quote and ASCII for other characters, and mark a cut with `...`.
  - When the file is about something else, say what it is before the quote:
    `- [owner/repo](https://...) (part), in a Node.js build guide: "Shell scripts with shellcheck"`.
  - Link the line that holds the quote, at a fixed commit, never line 1. Where only the comparison names
    the match, link the comparison file and quote it.

  Leave the section out when no match is known, which does not show that nobody else has the rule.

  An atom with `scope: stack` lists only rules about that stack. What counts is what the rule is about,
  not the file it is in. When a match shares only the principle, move it to the general atom that holds the
  principle. If there is none, propose one to the library's owner: raise a rule only if its reason holds
  outside the stack. Keep a stack's atom beside a general one only if an agent that follows the general
  rule would still get it wrong on that stack. Otherwise merge it, and move its matches there.
  Put the stack's detail in the general atom's Rule, and name the specific habit or command: agents never
  get `## Notes`, and in the atom tests the general wording alone was not enough.

  A draft may still have matches from before these rules. Redo them when the atom is reviewed: the
  checker reports a match without a quote, or with a link to line 1, as an error in a `reviewed` atom.

## House style

These are the library's standards for wording and layout. To change one, change it here first, then in
the checker if it checks it, then in every atom, all in one change.

**The checker reports these:**

- Punctuation is plain ASCII: straight quotes, `-`, `...`, `->`. Two exceptions: a symbol shown as
  itself, alone in backticks, and `sources`, where a locator quotes its file exactly.
- Lines are at most 110 characters; wrap prose at about 100. Code blocks and tables are exempt,
  and a link's address is not counted.
- One word per concept, and no contractions or Latin abbreviations:

  | write | not |
  |---|---|
  | repo | repository |
  | pull request | PR |
  | subagent | helper agent |
  | frontend, backend | front-end, back-end |
  | frontmatter | front matter |
  | allowlist, denylist | allow-list, deny-list |
  | do not, cannot | don't, can't |
  | for example, that is | e.g., i.e. |

  A word that is quoted or in backticks is left alone. The checker only warns about these, because a
  match can be right in its context.

**A person or an agent checks these:**

- The payload of a `rule`, a `command` or a `skill` speaks to the agent as "you", mostly in the imperative. A
  `guard` or a `pattern` describes a setup, and may say "the agent".
- The person the agent works for is "the user". The branch work is merged into is "the main branch".
- The repo a rule came from is "the source", and a second one "a second source". Neither appears in the
  payload or in `## Why`.
- List items that finish the sentence above them start in lowercase and end with `;`, the last with
  `.`. Items that are sentences start with a capital and end with `.`.
- `{{name}}` is a value the adopter fills in once. `<name>` is a value that differs at each use.
- In `## Notes`, another atom is named by its id in backticks, not as "the companion rule".
- What a review changed is recorded at the end of `## Notes`: "Added in review (<date>), not in the
  source: ...". A correction starts with "Corrected in review (<date>)".
- When a review finds an incident in `## Why`, move it to `## Seen in practice` without asking the user
  first, and show the before and after in the reply. Ask only about real judgment calls.
- A review finishes one atom at a time: write its decided changes and links into the file before
  starting on the next atom.

Param names are not restyled once published, because adopters' manifests name them. An id may change: a
manifest that gives the atom's `number` still finds it.

## What a linter or formatter covers

Each stack has one atom that names the linter and formatter every project on it uses, such as
`bash/shellcheck-and-shfmt`. A rule those tools report or fix gets no atom of its
own:

- If the check is off by default, the stack's atom says to turn it on.
- The stack's atom lists the covered rules in `## Notes`, each with the tool's name for the check, and
  the number of the atom it replaces, if there was one.
- A rule the tool catches only in part keeps its atom. Before deciding, run the tool on an example that
  breaks the rule.

## Deleting an atom

Only the library's owner decides to delete one. Add a row to `DELETED.md` in the library's root with the
reason and what covers the rule now, if anything, and remove every reference to the atom. Before writing
a new atom, look there: do not bring back a deleted rule unless the owner asks for it.

## A guard that carries code

A guard's `## Check` says what is refused or asked about, when, and by which mechanism. When the
source's code is worth keeping, put it beside the atom in `<slug>.files/`, cut down to the
one check, and name those files in `## Notes`. Copy code only from a repo whose license allows it.

## Domains

Start with these, and add one only when several atoms need it: `git`, `testing`, `writing`, `docs`,
`review`, `safety`, `workflow`, `sourcing` (where a claim comes from), `meta` (how rules are kept), and a
domain per stack (`rust`, `python`, `windows`). A topic narrower than a domain is a tag.

When an atom fits both a topic and a stack that has a domain:

- The stack's domain wins over `code`, `web` and `database`, if the atom needs that stack. An atom that
  only names the stack as an example, or holds in other stacks as well, stays with the topic. The
  `typescript` domain covers plain JavaScript too, so an atom for both is in `typescript`.
- Any other topic wins over the stack. A testing rule for React is in `testing`.
- Between two stacks where one builds on the other, take the narrower one only if the atom needs it: a
  rule that holds on plain PostgreSQL is in `postgres`, one that needs Supabase's own functions, keys or
  client is in `supabase`.

`INDEX.md` also lists the atoms by each value of `applies_to`, so a stack's atoms can be found whatever
their domain. Moving an atom to another domain changes its `id`, so move one only for a good reason, and
update every reference to it. Its `number` stays.

### Groups

A domain too long to scan is split into groups, one folder each. Every atom of such a domain is in a
group, and a slug is used once in the whole domain. The folders are the list of groups:

- `testing`: `browser` (and screenshots), `diagnosis` (of a failing run), `isolation` (and the test
  environment), `manual`, `mocks-and-fixtures` (and outside services), `mutation`,
  `performance-and-release`, `running` (the suite), `what-to-test`, `writing-tests`
- `code`: `concurrency` (and process lifecycle), `data` (files and sync too), `design`, `diagnosis` (and
  measuring), `errors`, `input-and-config`, `network` (retries and caching too), `readability` (comments
  and style too), `recovery` (and monitoring), `refactoring`
- `web`: `accessibility`, `css`, `extensions` (for browsers), `interface`, `security` (sign-in and privacy
  too), `serving` (and routing), `state` (and fetching data)
- `tooling`: `agent-tools` (hooks and scratch files too), `builds` (versions and releases too), `ci` (and
  deployment), `dependencies` (and the dev environment), `lint-and-gates`, `shell`

The id leaves the group out, so moving an atom between groups breaks no manifest: move the file with
`git mv` and fix the links to it. Add a group only when several atoms need it.
