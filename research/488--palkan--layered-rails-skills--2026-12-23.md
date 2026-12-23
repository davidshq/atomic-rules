# palkan/layered-rails-skills

- repo: https://github.com/palkan/layered-rails-skills
- stars: 488 (2026-12-23)
- commit read: `8fb4b26b674d` (2026-09-01)
- license: MIT, by its README; there is no license file
- author: Vladimir Dementyev, of Evil Martians, author of Layered Design for Ruby on Rails Applications
- read: the first part of `SKILL.md`, and the start of the references on the specification test and on
  callbacks. Not read: the other references and the commands.

## What it is

A skill that puts the ideas of the author's book to work: review a Rails codebase by layers, find what sits
in the wrong one, and plan how to move it step by step.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Request parameters stay out of the lower layers | [permitted params live in controllers](../atoms/rails/permitted-params-live-in-controllers.md) |
| Dependencies point one way | [the core does not know its extensions](../atoms/code/the-core-does-not-know-its-extensions.md) |
| Compare the code with the agreed patterns | [audit the code against the documented patterns](../atoms/review/audit-the-code-against-the-documented-patterns.md) |
| Extract when there is a reason | [extract when responsibilities pile up](../atoms/code/extract-when-responsibilities-pile-up.md) |

## Where it differs

- **An architecture, not single rules.** Its parts support one another, and few would make sense alone. Our
  four Rails atoms are small and independent.
- **One side of a debate.** The style of 37signals prefers rich models and few extra layers. See "Where they
  disagree" in [the overview](README.md).

## What we might learn

1. **Tests as a check of the design.** List what the tests of a class would have to describe. Whatever is
   not the job of its layer belongs lower down. It works in any language, and needs no Rails.
2. **Score callbacks by what they do.** One that sets a default value is harmless; one that sends mail or
   starts a process is a business step in hiding. The scale is more useful than "avoid callbacks".
3. **Flags that skip a callback are a symptom.** They show that the step does not always belong there.
4. **No global request state in models.** Reading the current user inside a model breaks it in jobs and
   consoles. It is a good candidate for a Rails atom.

## What not to take

- The layers as a rule for every Rails app. Small ones do not need them.
