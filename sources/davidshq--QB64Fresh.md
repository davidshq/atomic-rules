# Source report: davidshq/QB64Fresh

- repo: https://github.com/davidshq/QB64Fresh
- commit read: `7732e84e6d4b95980af70b55982ef9586bc5fcc7` (2026-02-03)
- license: none found. The library owner's own repo. No code was copied.
- extracted: 2026-12-22
- result: 12 atoms new or first attested here, 6 existing atoms gained a source, 7 passages skipped.
- second pass (2026-12-23, same commit), of the guides written for people: 3 atoms new or first attested here,
  1 existing atom gained a source, 1 passage skipped.
- third pass (2026-12-23, same commit), of guides and decision records: 4 atoms new or first attested here,
  5 existing atoms gained a source, 2 rows skipped.
- command pass (2026-12-23, same commit), a second reading of the commands, skills and rules: 2 atoms new or
  first attested here, 0 existing atoms gained or kept a source, 3 rows skipped.

## Origin

No rule names its author, so all are `origin: unknown`.

## Files read

- CLAUDE.md
- .cursor/rules/*.mdc (8 files)
- .claude/commands/*.md (6 files)
- .claude/hooks/load-context.sh
- .claude/settings.json
- docs/TESTING.md, SECURITY_MODEL.md, DEVELOPMENT.md, KEY_LEARNINGS.md: second pass
- docs/adrs/ (all 18 decision records): third pass
- docs/MEMORY_LIMITS.md, DEBUGGING.md: third pass

## Files not read, and why

- The rest of `docs/`: the architecture, language references, compatibility studies, plans and logs of one
  product.
- The parent folder holds near-identical copies of the commands. It is not a repo.

## Candidates

In **disposition**: `new` (a new atom was written; the note names other repos that attest it), `merged` (added as a source to an existing atom), `skipped` (no atom; the note says why).

| source | disposition | atom | note |
|---|---|---|---|
| CLAUDE.md, Pragmatic Engineering | new | code/build-the-smallest-thing-that-meets-the-request | also from Eccentric-Quality-Solutions/interactive-review, Eccentric-Quality-Solutions/udm-vpn-monitor, davidshq/chronicle |
| CLAUDE.md, Documentation, Best Practices, items 1, 4 and 6; Documentation Requirements by Item Type; .cursor/rules/qb64fresh-rust-docs.mdc, whole rule | new | code/doc-comments-say-what-the-name-does-not | also from Eccentric-Quality-Solutions/udm-vpn-monitor |
| CLAUDE.md, Common Pitfalls, "API assumptions"; .cursor/rules/qb64fresh-rust-patterns.mdc, last paragraph | new | code/read-the-definition-before-using-it | also from Eccentric-Quality-Solutions/udm-vpn-monitor |
| CLAUDE.md, Logging System; .cursor/rules/qb64fresh-logging.mdc, whole rule | new | docs/log-each-session-as-it-happens |  |
| CLAUDE.md, Tier 2: AgenticLogs/IndividualProblems/; .cursor/rules/qb64fresh-logging.mdc, Session start, item 4 | new | docs/write-up-a-hard-problem-while-solving-it |  |
| .claude/hooks/load-context.sh, whole file; .claude/settings.json, hooks.SessionStart; CLAUDE.md, Critical Codebase Knowledge, opening | new | meta/load-key-definitions-at-session-start |  |
| CLAUDE.md, Adding a New Language Feature; .cursor/rules/qb64fresh-compiler-knowledge.mdc, Adding a language feature | new | meta/recipes-for-changes-that-cross-layers | also from davidshq/forgetfulme |
| .claude/commands/refactor.md, last paragraph | new | review/a-review-request-means-report-and-stop | also from Eccentric-Quality-Solutions/interactive-review, davidshq/forgetfulme |
| .claude/commands/codebase-review.md, whole command | new | review/check-the-whole-codebase-and-its-direction | also from Eccentric-Quality-Solutions/udm-vpn-monitor, davidshq/chronicle |
| CLAUDE.md, Safety: Memory Limits; .cursor/rules/qb64pe-compile.mdc, item 3 | new | safety/cap-the-memory-of-risky-runs | also from Eccentric-Quality-Solutions/udm-vpn-monitor |
| .cursor/rules/qb64pe-compile.mdc, item 1 | new | workflow/check-which-build-is-running-before-diagnosing | also from Eccentric-Quality-Solutions/interactive-review |
| CLAUDE.md, Tooling, second bullet | new | workflow/use-the-projects-own-tools-on-it |  |
| CLAUDE.md, TODO and Completed Item Maintenance | merged | docs/completed-work-moves-to-the-archive |  |
| .cursor/rules/qb64fresh-codegen.mdc, whole rule | merged | docs/never-hand-edit-generated-files |  |
| .claude/commands/review.md, whole command | merged | review/review-the-sessions-own-changes |  |
| CLAUDE.md, Logging Best Practices, first bullet | merged | safety/nothing-private-in-the-repo |  |
| .cursor/rules/qb64fresh-core.mdc, Directory context | merged | safety/reference-clones-are-read-only |  |
| CLAUDE.md, Lessons Learned, "When recommending tools" | merged | sourcing/check-outside-facts-in-their-source |  |
| CLAUDE.md, educational value | skipped | | goal of this project |
| CLAUDE.md, architecture decisions, key files, project structure, type definitions | skipped | | facts about one codebase |
| CLAUDE.md and qb64fresh-rust-patterns.mdc, borrow checker and Range patterns | skipped | | the compiler reports these |
| CLAUDE.md, permission to use sed | skipped | | one tool permission |
| CLAUDE.md, Rust style and naming | skipped | | standard language conventions |
| qb64fresh-testing.mdc, dollar signs and the shell | skipped | | shell detail; close to tooling/no-backslash-text-through-the-shell |
| .claude/commands/docs.md, explain.md, test.md | skipped | | generic prompts with no rule of their own |

## Candidates, second pass

| source | disposition | atom | note |
|---|---|---|---|
| docs/SECURITY_MODEL.md, Security Considerations; Recommendations for Programmers | new | code/pass-arguments-as-a-list-not-a-shell-string |  |
| docs/TESTING.md, Error Recovery Tests | skipped |  | atom deleted in review by the owner, 2026-12-23 |
| docs/TESTING.md, Golden Tests | new | testing/golden-files-change-only-on-purpose |  |
| docs/TESTING.md, Property-Based Tests | merged | testing/property-tests-for-crisp-invariants |  |
| docs/DEVELOPMENT.md, setup and tools; docs/KEY_LEARNINGS.md | skipped | | setup steps, and facts about one codebase |

## Candidates, third pass

| source | disposition | atom | note |
|---|---|---|---|
| docs/adrs/ADR-0012-preprocessor-architecture.md, Cycle Detection; Safety Limits; Error Types | new | code/bound-recursion-over-user-input |  |
| docs/adrs/ADR-0010-parser-modularization.md, Decision | new | code/group-modules-by-feature-not-by-kind |  |
| docs/adrs/ADR-0016-intentional-behavioral-differences.md, Policy; docs/adrs/ADR-0014-scope-and-excluded-features.md, Context; Positive | new | docs/list-the-intentional-differences |  |
| docs/adrs/ADR-0006-graphics-system.md, Rationale; Backend Selection via Feature Flags; docs/adrs/ADR-0007-audio-system.md, Decision | new | testing/test-device-output-through-a-recording-backend |  |
| docs/adrs/ADR-0011-error-handling.md, Error Recovery; Rationale | skipped |  | atom deleted in review by the owner, 2026-12-23 |
| docs/adrs/ADR-0014-scope-and-excluded-features.md, Decision | merged | docs/keep-a-not-doing-list |  |
| docs/adrs/ADR-0017-generated-code-is-ephemeral.md, Rule | merged | docs/never-hand-edit-generated-files |  |
| docs/adrs/ADR-0018-compiler-execution-resource-limits.md, Policy | merged | safety/cap-the-memory-of-risky-runs |  |
| docs/MEMORY_LIMITS.md, Critical: Always Set Memory Limits; Built-in Source Size Limits | merged | safety/cap-the-memory-of-risky-runs |  |
| ADR-0001 to 0005, 0008, 0009, 0013, 0015 | skipped |  | choices of language, tools and architecture for one compiler |
| ADR-0002, one code generator behind a narrow interface | skipped |  | a layer for a second backend that does not exist; see code/build-the-smallest-thing-that-meets-the-request |

## Candidates, command pass

Where this table and an earlier one disagree about a passage, this one holds.

| source | disposition | atom | note |
|---|---|---|---|
| .claude/commands/refactor.md, whole command | new | code/suggest-refactorings-and-let-the-user-pick |  |
| .claude/commands/test.md, whole command | new | testing/cover-a-change-with-the-right-tests |  |
| codebase-review, review commands | skipped |  | covered by the review atoms, which already cite it |
| docs command | skipped |  | covered by code/doc-comments-say-what-the-name-does-not and docs/bring-a-document-up-to-date |
| explain command | skipped |  | an outline for an explanation; an agent asked to explain code does this without it |
