# emilkowalski/skills

- repo: https://github.com/emilkowalski/skills
- stars: 67,698 (2026-12-23)
- commit read: `82d613b20ae1` (2026-12-17)
- license: MIT
- read: most of `emil-design-eng`, `review-animations`, `learn-taste`, `break-ui` and `pick-ui-library`, and
  the start of `fix-layout-shift`. Not read: the other 17 skills.

## What it is

23 skills by Emil Kowalski, a design engineer known for the Sonner and Vaul components. They cover motion
and the details of an interface: whether to animate at all, how fast, and how to review it.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Honor the setting for reduced motion | [respect reduced motion](../atoms/web/accessibility/respect-reduced-motion.md) |
| Find what moves the layout, and reserve its space | [images get a reserved slot](../atoms/web/css/images-get-a-reserved-slot.md) |
| Hover effects only where a pointer can hover | [actions shown on hover stay visible on touch](../atoms/web/css/actions-shown-on-hover-stay-visible-on-touch.md) |
| Turn the user's corrections into rules | [record the lessons of a session](../atoms/docs/record-the-lessons-of-a-session.md) |
| See what is installed before choosing a library | [the existing stack comes first](../atoms/code/design/existing-stack-before-preferred-stack.md) |

## Where it differs

- **An expert's judgment, with numbers.** Interface motion stays under 300 ms, eases out on entry, and moves
  only transform and opacity.
- **Craft, not failure.** The reasons are how a thing feels in use. Ours are mostly what broke.

## What we might learn

1. **Test with the worst plausible data.** `break-ui` reads the limits in the schema and fills one dataset
   with the longest names, empty lists and largest counts they allow. A development switch turns it on. It
   reports before it fixes. We have [an atom on fixing
   overflow](../atoms/web/css/fix-overflow-at-the-flex-item.md), but none on looking for it.
2. **A filter for new rules.** `learn-taste` keeps only what the user really corrected, never invents a
   reason, aims at the kind of mistake and not the instance, and prefers a check to a sentence. If a rule
   failed, it is rewritten, not repeated. This would sharpen our atom on lessons.
3. **How often decides whether it moves.** What a user does a hundred times a day, or by keyboard, gets no
   animation. It is a clear test for something usually left to taste.
4. **Reproduce a layout shift under bad conditions**: slow connection and no cache. Otherwise the developer
   never sees it.

## What not to take

- The easing curves and durations as rules for everyone. They suit one style of product.
