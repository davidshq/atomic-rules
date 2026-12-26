# thedaviddias/Front-End-Checklist

- repo: https://github.com/thedaviddias/Front-End-Checklist
- stars: 75,072 (2026-12-23)
- commit read: `4bab469fa872` (2026-12-05)
- license: MIT
- read: the start of `README.md` and `AGENTS.md`, two of the skills, and the names and priorities of all
  rule files. The rules themselves were counted, not read.

## What it is

A long-standing checklist for web pages, now rewritten for agents. It holds 386 rules in eleven categories.
Each has a priority, a difficulty, and prompts to check, to fix and to explain it. A generator turns every
rule into a skill, and a server lets an agent search them.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Images state their size | [images get a reserved slot](../atoms/web/css/images-get-a-reserved-slot.md) |
| Headings in order, ids unique | [headings do not skip levels](../atoms/web/accessibility/headings-do-not-skip-levels.md), [ids are unique](../atoms/web/accessibility/ids-are-unique-per-instance.md) |
| A link to skip to the content | [a skip link comes first](../atoms/web/accessibility/a-skip-link-comes-first.md) |
| Security headers | [send the basic security headers](../atoms/web/security/send-the-basic-security-headers.md) |
| Generated skills with one source | [never edit generated files by hand](../atoms/docs/never-hand-edit-generated-files.md) |

## Where it differs

- **The closest relative in structure.** One file per rule, metadata at the top, a checker for the format,
  generated output. The two projects arrived at nearly the same shape.
- **Breadth against evidence.** They cover the whole of the web front end. Our 53 web atoms cover what went
  wrong in real repos, and say where.
- **Rules on the product, not on the agent.** Nothing there tells an agent how to work.

## What we might learn

1. **Separate instructions for checking and for fixing.** A check can then run over an old codebase without
   changing it. Our atoms mostly say what to do while writing.
2. **A priority on each rule.** 19 are critical, 134 high, 208 medium and 25 low. A reader with an hour
   starts at the top. START-HERE does this by hand for 30 atoms.
3. **Search instead of an index.** An agent asks for the rules on images and gets those. See also
   [ui-ux-pro-max](168473--nextlevelbuilder--ui-ux-pro-max-skill--2026-12-23.md), point 1.
4. **A list to compare our web domain with.** Search engines (93 rules) and performance (43) are areas where
   we have few atoms or none.

## What not to take

- 386 skills installed at once. Their descriptions alone would fill the space that an agent has for them.
