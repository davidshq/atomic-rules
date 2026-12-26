# twostraws/SwiftUI-Agent-Skill

- repo: https://github.com/twostraws/SwiftUI-Agent-Skill
- stars: 6,818 (2026-12-23)
- commit read: `f2920b639952` (2026-10-26)
- license: MIT
- author: Paul Hudson, author of Hacking with Swift
- read: `SKILL.md` in full, without its reference files; and `AGENTS.md` of
  [twostraws/SwiftAgents](https://github.com/twostraws/SwiftAgents) in full (1,496 stars, commit
  `70132f3d1156`, 2026-03-05, no license stated).

## What it is

A skill that reviews SwiftUI code, and an older rules file for Swift projects. Both exist for one reason:
models learned from years of old Swift code, and keep writing it.

## Overlap with our atoms

| Theirs | Ours |
|---|---|
| Current APIs in place of old ones | [no new uses of deprecated APIs](../atoms/code/refactoring/no-new-uses-of-deprecated-apis.md) |
| Do not invent problems; skip files that are clean | [verify a finding first](../atoms/review/verify-a-finding-before-reporting-or-fixing-it.md) |
| Modernizing is offered, not done unasked | [suggest refactorings and let the user pick](../atoms/code/refactoring/suggest-refactorings-and-let-the-user-pick.md) |
| Split large views into files | [extract when responsibilities pile up](../atoms/code/design/single-responsibility.md) |

## Where it differs

- **A language that we do not cover.** We have no Swift atoms.
- **It corrects knowledge, not behavior.** Ours assume that the model knows its language, and guide how it
  works.

## What we might learn

1. **A kind of rule that we lack: what the model has wrong.** Each line is "use this, not that" for
   something that changed after most of the training text was written. Such a list is short, easy to check
   and very useful. It could exist for any fast-moving framework.
2. **State which version exists.** The file says that iOS 26 is real, because a model may "correct" it. A
   date and a version number stop a whole class of mistakes.
3. **One rule per finding, with before and after.** The reader sees at once what to do.
4. **Keep the deployment target.** New syntax must not raise the lowest supported version without a
   decision. This holds for browsers and runtimes too.

## What not to take

- The text of SwiftAgents, which has no license. Only the ideas can be used.
- Such rules without a date. They become wrong by the same process that made them necessary.
