# ghostty-org/ghostty

- repo: https://github.com/ghostty-org/ghostty
- stars: 65,428 (2026-12-23)
- commit read: `3b9972e41e76` (2026-12-23)
- license: MIT
- author: Mitchell Hashimoto, founder of HashiCorp
- read: the root `AGENTS.md` and `AI_POLICY.md`, both in full. The rules files in subfolders were counted,
  not read.
- note: the stars are for the product, a terminal. Only its rules for agents, and for people who use them,
  are compared here.

## What it is

A rules file of about 225 words, with more files in the folders that need them, and a policy on
contributions made with AI.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Commands and layout first | [keep a layout map](../atoms/docs/keep-a-layout-map.md) |
| Rules load where they apply | [place each convention by when it must fire](../atoms/meta/place-each-convention-by-when-it-must-fire.md) |
| An agent never opens an issue or a pull request | [only on an explicit request](../atoms/git/commit-only-on-an-explicit-request.md) |

## Where it differs

- **The shortest in this survey.** It gives commands and a map, and trusts the model with the rest. This
  repo loads about 4,100 words.
- **It is written for strangers.** Our atoms guide the owner's own agent. This policy protects maintainers
  from the agents of others.
- **It wants AI use disclosed.** Our atom removes the credit to an agent.

## What we might learn

1. **A policy for contributors is its own subject.** Disclose the use of AI, understand every line you
   submit, and have a person edit the text of an issue. We have nothing for a repo that takes contributions
   from outside.
2. **Our atom on attribution needs a limit.** When a project asks for disclosure, its rule must win. The
   atom's reason admits that some projects decide the other way, but the rule itself makes no exception for
   work sent to someone else's repo. One line would settle it.
3. **A small root and local files.** Ten rules files sit in the tree beside the code that they describe. Our
   library assumes one file with imports.

## What not to take

- The policy word for word. It suits a large public project with many unknown contributors.
