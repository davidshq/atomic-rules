# Source report: o19s/splainer-search

- repo: https://github.com/o19s/splainer-search, read from a fresh clone of the public main branch
- commit read: `5a5abc63cdbf65a23b9a13da21d29a3a03cfa64d` (2026-11-30)
- license: Apache-2.0. Practices are restated in the library's own words; no code was copied.
- extracted: 2026-12-23
- result: 1 atom new or first attested here, 4 existing atoms gained a source, 3 passages skipped.

## Origin

The rules are written by a person, in the first and second person, so they are `origin: user`.

## Files read

- .cursor/rules/GENERAL.md
- CLAUDE.md

## Files not read, and why

- The rest of the repo: product documents and code.

## Candidates

In **disposition**: `new` (a new atom was written; the note names other repos that attest it), `merged` (added as a source to an existing atom), `skipped` (no atom; the note says why).

| source | disposition | atom | note |
|---|---|---|---|
| .cursor/rules/GENERAL.md, "If you are finding a specific portion of code difficult to understand" | new | workflow/say-when-code-is-hard-to-work-with |  |
| .cursor/rules/GENERAL.md, "Review your code for errors" | merged | review/review-the-sessions-own-changes |  |
| .cursor/rules/GENERAL.md, "Create tests when you write new code" | merged | testing/new-logic-ships-with-its-test |  |
| .cursor/rules/GENERAL.md, first bullet | merged | workflow/no-unrequested-hardening |  |
| .cursor/rules/GENERAL.md, last bullet | merged | workflow/preserve-behavior-unless-authorized |  |
| GENERAL.md, "Use the web to find best practices" | skipped |  | no trigger; sourcing/check-outside-facts-in-their-source says when |
| GENERAL.md, "Prioritize clarity over conciseness"; "Run tests on the code you change" | skipped |  | too general, or covered by the testing atoms |
| CLAUDE.md | skipped |  | a pointer to the Cursor rules |
