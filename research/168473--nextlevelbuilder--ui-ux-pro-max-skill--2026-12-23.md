# nextlevelbuilder/ui-ux-pro-max-skill

- repo: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- stars: 168,473 (2026-12-23)
- commit read: `96cb39333488` (2026-12-23)
- license: MIT
- read: the main skill in full and part of the README. Not read: the data files, the search script and the
  six smaller skills. The advice in the data was not checked.

## What it is

A design reference that an agent searches. A script looks up styles, palettes, font pairings, UX guidelines
and notes for 23 stacks in local tables, and can write a design system for the project into a file.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Contrast, keyboard, labels | [new UI meets WCAG AA](../atoms/web/accessibility/new-ui-meets-wcag-aa.md) |
| Do not rely on hover; targets of 44 by 44 | [actions shown on hover stay visible on touch](../atoms/web/css/actions-shown-on-hover-stay-visible-on-touch.md) |
| Reserve space for images | [images get a reserved slot](../atoms/web/css/images-get-a-reserved-slot.md) |
| Tokens, not raw hex values | [design tokens, not literals](../atoms/web/css/design-tokens-not-literals.md) |
| Errors beside their field | [errors are tied to their field](../atoms/web/accessibility/errors-are-tied-to-their-field.md) |
| Not by color alone; reduced motion | [status is never shown by color alone](../atoms/web/accessibility/status-is-never-shown-by-color-alone.md), [respect reduced motion](../atoms/web/accessibility/respect-reduced-motion.md) |

## Where it differs

- **Looked up, not loaded.** Hundreds of entries cost nothing until a search returns a few. An adopter of
  our library loads every atom they pick.
- **It recommends taste** (which palette for a spa). We keep taste out, or mark it `personal`.
- **Entries have no reason or source** in what the skill shows.

## What we might learn

1. **Search as a way in.** [INDEX.md](../INDEX.md) has 515 entries and over 160,000 characters. adopt-atoms
   could offer a query by topic and stack instead of reading the whole index. The data is already in the
   frontmatter.
2. **Say when a lookup found nothing.** The skill must not present general advice as if it came from the
   data; it retries once, then says "no match, using defaults". A good general rule for any agent that
   searches, and close to [check fuzzy search results for an exact
   match](../atoms/code/data/check-fuzzy-search-results-for-an-exact-match.md).
3. **A master file with overrides.** One design file for the project and one per page that wins over it. It
   is a clear pattern for any rules that have exceptions by area.
4. **Priority order for a review**: accessibility and touch first, decoration last.

## What not to take

- The generated design system as a starting point for a real product. It is a match on keywords, and
  [taste-skill](132901--Leonxlnx--taste-skill--2026-12-23.md) and
  [impeccable](130167--pbakaus--impeccable--2026-12-23.md) both exist to avoid the result.
- The tables of styles and palettes. They are reference data, not practices, and would age here.
