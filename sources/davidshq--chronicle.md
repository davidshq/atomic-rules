# Source report: davidshq/chronicle

- repo: https://github.com/davidshq/chronicle
- commit read: `454d9554bbd136f9260058c6272845f6f200e96d` (2026-09-30)
- license: none found. The library owner's own repo. No code was copied.
- extracted: 2026-12-22
- result: 5 atoms new or first attested here, 3 existing atoms gained a source, 3 passages skipped.
- second pass (2026-12-23, same commit), of the guides written for people: 3 atoms new or first attested here,
  0 existing atoms gained a source, 1 passage skipped.
- command pass (2026-12-23, same commit), a second reading of the commands and CLAUDE.md: 1 atom new or
  first attested here, 1 row skipped.

## Origin

The code-review command is in the owner's voice and is `origin: user`; the rest is `unknown`.

## Files read

- CLAUDE.md
- .claude/commands/code-review.md, codebase-review.md, run-tests.md
- openspec/config.yaml (the unedited template)
- .github/workflows/ci.yml
- docs/DEVELOPMENT.md: second pass
- docs/PLUGIN-BEST-PRACTICES.md: second pass

## Files not read, and why

- OpenSpec skills and commands, where present: vendored (`author: openspec`, `generatedBy`), not
  read.
- `.claude/settings.local.json`: one person's local permission list.

## Candidates

In **disposition**: `new` (a new atom was written; the note names other repos that attest it), `merged` (added as a source to an existing atom), `skipped` (no atom; the note says why).

| source | disposition | atom | note |
|---|---|---|---|
| .claude/commands/code-review.md, "Are you overarchitecting"; "We want to write good code but also pragmatic code" | new | code/build-the-smallest-thing-that-meets-the-request | also from Eccentric-Quality-Solutions/interactive-review, Eccentric-Quality-Solutions/udm-vpn-monitor, davidshq/QB64Fresh |
| CLAUDE.md, Key Design Decisions, "Restart-safe capture" | new | code/write-state-files-atomically | also from Eccentric-Quality-Solutions/udm-vpn-monitor |
| .claude/commands/codebase-review.md, whole command | new | review/check-the-whole-codebase-and-its-direction | also from Eccentric-Quality-Solutions/udm-vpn-monitor, davidshq/QB64Fresh |
| CLAUDE.md, Watchdog; Key Design Decisions, "Fail-safe watchdog" | new | tooling/a-monitoring-hook-never-blocks-the-session |  |
| .claude/commands/code-review.md, "In the process of debugging..." | new | workflow/undo-a-fix-that-did-not-help | also from Eccentric-Quality-Solutions/udm-vpn-monitor |
| .claude/commands/codebase-review.md, first bullet | merged | review/rate-each-item-for-priority |  |
| .claude/commands/code-review.md, whole command | merged | review/review-the-sessions-own-changes |  |
| CLAUDE.md, Code Quality, first bullet | merged | testing/run-the-commit-hook-checks-before-handing-over |  |
| CLAUDE.md, raw archive as ground truth, derived layers rebuilt | skipped | | architecture of this program; could become an atom if a second source says it |
| CLAUDE.md, fixed binary path, store pointer, layout, configuration | skipped | | facts about one codebase |
| .claude/commands/run-tests.md | skipped | | one line, no rule |

## Candidates, second pass

| source | disposition | atom | note |
|---|---|---|---|
| docs/DEVELOPMENT.md, Rebuild derived layers from raw; Check raw integrity | new | code/keep-the-raw-data-and-rebuild-the-rest |  |
| docs/DEVELOPMENT.md, Getting Started, "--store <dir> is the key development flag"; Development Workflow | new | testing/development-runs-use-a-scratch-store |  |
| docs/DEVELOPMENT.md, Note, "Claude Code caches plugins by version" | new | tooling/raise-the-version-with-every-plugin-change |  |
| docs/PLUGIN-BEST-PRACTICES.md, manifest, commands, skills, servers | skipped | | reference for one plugin system; hooks that must not block are in tooling/a-monitoring-hook-never-blocks-the-session |

## Candidates, command pass

The code-review commands and the rest of CLAUDE.md gave nothing new.

| source | disposition | atom | note |
|---|---|---|---|
| CLAUDE.md, The capture engine; src/capture/engine.rs, `sync_file` | new | code/read-a-growing-file-up-to-its-last-full-line | the first pass took only the atomic save from this passage |
| run-tests command | skipped |  | one line; covered by the testing atoms |
