# Source report: opensearch-project/OpenSearch-Dashboards

- repo: https://github.com/opensearch-project/OpenSearch-Dashboards
- commit read: `7a1bc7252ccf4cf0e79bbf9ef4f0612a3698449d` (2026-03-20)
- license: Apache-2.0. No code was copied.
- extracted: 2026-12-22
- result: 1 atoms new or first attested here, 2 existing atoms gained a source, 4 passages skipped.
- second pass (2026-12-23, same commit), of the guides written for people: 14 atoms new or first attested here,
  3 existing atoms gained a source, 3 passages skipped.
- command pass (2026-12-23, same commit), a second reading of the commands, skills and rules: 1 atom new or
  first attested here, 0 existing atoms gained or kept a source, 1 row skipped.

## Origin

An upstream project, not the owner's. Practices are restated in the library's own words, and no code
was copied. All are `origin: unknown`.

## Files read

- CLAUDE.md
- DEVELOPER_GUIDE.md (Code guidelines, Submit pull request): second pass
- TESTING.md (Test guidelines): second pass
- packages/osd-i18n/GUIDELINE.md: second pass
- src/core/CONVENTIONS.md, PRINCIPLES.md: second pass

## Files not read, and why

- `.claude/settings.local.json`: one person's local permission list.
- The rest of the repo: product documents and code.

## Candidates

In **disposition**: `new` (a new atom was written; the note names other repos that attest it), `merged` (added as a source to an existing atom), `skipped` (no atom; the note says why).

| source | disposition | atom | note |
|---|---|---|---|
| CLAUDE.md, Analyzing CI Failures for a PR | new | tooling/read-ci-failures-from-the-summary-first |  |
| CLAUDE.md, Testing Conventions, "Selenium is legacy" | merged | code/no-new-uses-of-deprecated-apis |  |
| CLAUDE.md, Core API Changes | merged | docs/code-change-updates-its-docs-in-the-same-change |  |
| CLAUDE.md, commands, architecture, plugin structure | skipped | | facts about one codebase |
| CLAUDE.md, code conventions | skipped | | project style |
| CLAUDE.md, pull request sign-off | skipped | | project policy |
| CLAUDE.md, Cypress selectors, intercepts and UTC | skipped | | framework usage; the part on delays is covered by testing/wait-on-state-and-freeze-the-clock |

## Candidates, second pass

| source | disposition | atom | note |
|---|---|---|---|
| DEVELOPER_GUIDE.md, Avoid magic numbers/strings | new | code/a-number-shows-where-it-comes-from |  |
| DEVELOPER_GUIDE.md, Avoid mutability and state | new | code/do-not-change-what-the-caller-passed-in |  |
| DEVELOPER_GUIDE.md, Return/throw early from functions | new | code/handle-the-exceptions-first-and-return | also from Eccentric-Quality-Solutions/udm-vpn-monitor |
| DEVELOPER_GUIDE.md, Use descriptive conditions; Name regular expressions; Use ternary operators only for small, simple code | new | code/name-a-condition-that-is-not-obvious |  |
| DEVELOPER_GUIDE.md, Best practices for pull request | new | git/small-pull-requests-that-stand-alone |  |
| TESTING.md, Functional tests, Guidelines, second bullet | new | testing/each-test-sets-up-its-own-state |  |
| TESTING.md, Unit tests, Guidelines, first two bullets | new | testing/no-snapshots-of-components |  |
| TESTING.md, Functional tests, Guidelines, third bullet | new | testing/prepare-browser-tests-through-the-api |  |
| DEVELOPER_GUIDE.md, Avoid using `var` to declare variables; Use strict equality checks; Prefer modern JavaScript/TypeScript syntax | new | typescript/const-and-strict-equality |  |
| DEVELOPER_GUIDE.md, Use native ES2015 module syntax; Use named exports | new | typescript/named-exports-not-default |  |
| DEVELOPER_GUIDE.md, Avoid non-null assertions | new | typescript/no-non-null-assertions |  |
| DEVELOPER_GUIDE.md, Avoid using `@ts-ignore` | new | typescript/no-type-error-suppression-at-all |  |
| DEVELOPER_GUIDE.md, How to generate ids? | new | web/ids-are-unique-per-instance |  |
| packages/osd-i18n/GUIDELINE.md, Splitting; Text with plurals | new | web/never-build-a-sentence-from-pieces |  |
| DEVELOPER_GUIDE.md, Do not comment out code | merged | code/remove-debug-code-do-not-comment-it-out |  |
| TESTING.md, Functional tests, Guidelines, third bullet | merged | testing/wait-on-state-and-freeze-the-clock |  |
| DEVELOPER_GUIDE.md, Avoid `any` whenever possible | merged | typescript/no-any-in-typescript |  |
| DEVELOPER_GUIDE.md, file names, quotes, destructuring, thunks, comment slashes, API paths | skipped | | style of one project |
| packages/osd-i18n/GUIDELINE.md, message ids and components | skipped | | one library |
| src/core/CONVENTIONS.md; PRINCIPLES.md | skipped | | plugin structure of one platform |

## Candidates, command pass

Where this table and an earlier one disagree about a passage, this one holds.

| source | disposition | atom | note |
|---|---|---|---|
| CLAUDE.md, Core API Changes | new | tooling/public-interface-changes-show-up-in-review |  |
| CLAUDE.md, plugin lifecycle, naming, commands | skipped |  | conventions of one codebase |
