# Source report: Eccentric-Quality-Solutions/ruledex

- repo: https://github.com/Eccentric-Quality-Solutions/ruledex (private)
- commit read: `a2caa6ddc7c890079021378004b433db62ce1785` (2026-09-09)
- license: none found. The library owner's own repo. No code was copied.
- extracted: 2026-12-22
- permission: the owner of the organization approved using this private repo (2026-12-23).
- result: 3 atoms new or first attested here, 4 existing atoms gained a source, 3 passages skipped.

## Origin

No author is recorded, so all are `origin: unknown`. Dates are those of the commits that added the
passages.

## Files read

- AGENTS.md
- .claude/skills/ruledex-sandbox-run/SKILL.md
- TODO.md (Deliberately not doing)

## Candidates

In **disposition**: `new` (a new atom was written; the note names other repos that attest it), `merged` (added as a source to an existing atom), `skipped` (no atom; the note says why).

| source | disposition | atom | note |
|---|---|---|---|
| AGENTS.md, Do not build a package manager, "the installed file is the record"; TODO.md, Deliberately not doing, first item | new | code/derive-the-state-do-not-keep-a-second-ledger |  |
| AGENTS.md, Never run a writing command against the live store; .claude/skills/ruledex-sandbox-run/SKILL.md, opening; sections 1 to 3; Reporting | new | safety/try-writing-commands-on-a-clone-first |  |
| .claude/skills/ruledex-sandbox-run/SKILL.md, Driving the TUI headlessly; Reporting | new | tooling/drive-a-terminal-program-through-a-pty |  |
| AGENTS.md, Store writes go through `internal/fsx` | merged | code/write-state-files-atomically |  |
| TODO.md, Deliberately not doing | merged | docs/keep-a-not-doing-list |  |
| AGENTS.md, opening | merged | meta/one-rules-file-imported-per-tool |  |
| AGENTS.md, Docs must not name real repos, paths, or hosts | merged | safety/nothing-private-in-the-repo |  |
| AGENTS.md, "The curation layer must not be single-copy" | skipped | | an uncommitted edit, so there is no commit to cite. Worth an atom once committed: curated data is not finished until it is pushed |
| AGENTS.md, do not build a package manager | skipped | | a product decision; its principle is code/derive-the-state-do-not-keep-a-second-ledger |
| AGENTS.md, file modes in the two write helpers | skipped | | a fact about one codebase |
