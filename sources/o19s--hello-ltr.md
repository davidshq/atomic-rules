# Source report: o19s/hello-ltr

- repo: https://github.com/o19s/hello-ltr, read from a fresh clone of the public main branch
- commit read: `39365b384377019e0b3aa35e61b8c2cec4bad2c1` (2026-08-10)
- license: Apache-2.0. Practices are restated in the library's own words; no code was copied.
- extracted: 2026-12-23
- result: 2 atoms new or first attested here, 3 existing atoms gained a source, 4 passages skipped.

## Origin

The commands and rules are in a person's voice ("You usually get it wrong"), so they are `origin: user`. An older
copy of the two commands was read before in `davidshq/ruledex-store`, and is cited there.

## Files read

- .cursorrules
- .cursor/commands/prepare-for-commit.md, review-code-changes.md
- .githooks/commit-msg

## Files not read, and why

- The rest of the repo: notebooks and product code.

## Candidates

In **disposition**: `new` (a new atom was written; the note names other repos that attest it), `merged` (added as a source to an existing atom), `skipped` (no atom; the note says why).

| source | disposition | atom | note |
|---|---|---|---|
| .cursor/commands/prepare-for-commit.md, whole command | new | git/prepare-the-staged-changes-for-a-commit | also from Eccentric-Quality-Solutions/udm-vpn-monitor, davidshq/obsidian-plugins-advanced |
| .cursorrules, first four bullets | new | python/run-python-in-the-projects-environment |  |
| .cursorrules, "When running tests, make sure the output is streamed" | merged | tooling/tee-dont-hide-command-output |  |
| .cursorrules, "Always use uv"; "DO NOT uses pyenv" | merged | tooling/use-the-projects-package-manager |  |
| .cursorrules, "Whenever providing hard-coded dates" | merged | writing/use-todays-date-from-the-system |  |
| review-code-changes command | skipped |  | covered by review/review-the-sessions-own-changes, through the copy in davidshq/ruledex-store |
| .cursorrules, run pyright after a type change; lint after an edit | skipped |  | covered by testing/run-the-commit-hook-checks-before-handing-over |
| .cursorrules, update the original issue document with the fix | skipped |  | covered by docs/one-home-per-kind-of-information |
| .githooks/commit-msg | skipped |  | an empty placeholder |
