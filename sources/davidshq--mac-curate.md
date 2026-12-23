# Source report: davidshq/mac-curate

- repo: https://github.com/davidshq/mac-curate (private), read from a local checkout
- commit read: `fad532efef240b2840d15335dcce98014be1f71e` (2026-06-05)
- license: none found. The library owner's own repo.
- extracted: 2026-12-22
- result: cited by 2 new atoms, some shared with the other mac-project repos; 2 existing atoms
  gained a source; 2 rows skipped
- second pass (2026-12-23, same commit), of guides and decision records: 5 atoms new or first attested here,
  2 existing atoms gained a source, 2 rows skipped.
- 1 of the skipped passages is not listed, because the repo is private.

## Origin

Every commit has the same author, so authorship says nothing about whether a person or an agent wrote a
rule. Atoms are `origin: unknown` unless the text itself says who asked for it.

## Files read

| path | note |
|---|---|
| CLAUDE.md | read whole |
| .cursor/rules/project-local-standards.mdc, react-local-standards.mdc | read whole |
| eslint.config.js, .github/workflows/ci.yml | read whole |
| docs/ARCHITECTURE.md, DECOUPLING.md, DESIGN_REVIEW.md, TESTING.md, TEST_SUITE_REVIEW.md | second pass |

The other rules are linked from `davidshq/mac-ai` and are in its report.

## Candidates

| source | disposition | atom | note |
|---|---|---|---|
| CLAUDE.md, Mandatory | merged | meta/one-rules-file-imported-per-tool | variant |
| CLAUDE.md, Mutation Testing | merged | testing/mutation-testing-runs-incrementally |  |
| project-local, Layering | new | web/only-the-data-layer-calls-the-backend | with davidshq/mac |
| project-local, Shared Cursor rules | new | meta/share-rules-between-repos-from-one-source | with mac-ai |
| project-local, the rest; react-local | skipped |  | stack, layout and routes of one app |
| eslint.config.js; ci.yml | skipped |  | standard set-up |

## Candidates, second pass

| source | disposition | atom | note |
|---|---|---|---|
| docs/DECOUPLING.md, KV is eventually consistent | new | code/a-cache-does-not-decide-who-is-locked-out |  |
| docs/DECOUPLING.md, Decisions; Move curation schema ownership to mac-curate | new | code/one-program-writes-each-field |  |
| docs/TEST_SUITE_REVIEW.md, Edit (weak / over-mocked) | new | testing/test-path-checks-on-a-real-folder |  |
| docs/TEST_SUITE_REVIEW.md, Headline; Edit (weak / over-mocked); Notes | new | testing/test-sql-against-a-real-database |  |
| docs/DESIGN_REVIEW.md, 6. Some control semantics and accessibility details still need work | new | web/buttons-state-their-type |  |
| docs/TESTING.md, PostgreSQL integration (`server/integration/*.pg.test.ts`) | merged | safety/destructive-test-helpers-check-the-database-name |  |
| docs/DESIGN_REVIEW.md, 2. Raw utility colors are overused across the app | merged | web/design-tokens-not-literals |  |
| DESIGN_REVIEW.md, header, filters, tables, roadmap | skipped |  | findings about one interface |
