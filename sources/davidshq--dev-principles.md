# Source report: davidshq/dev-principles

- repo: https://github.com/davidshq/dev-principles (private)
- commit read: `59987ac99317f3c95b7bf16ffc28f7431ba838fe` (2026-03-14)
- license: none found. The library owner's own repo. No code was copied.
- extracted: 2026-12-22
- result: 2 atoms new or first attested here, 2 existing atoms gained a source, 3 passages skipped.

## Origin

The README says the owner wrote it for themselves and for agents, so all are `origin: user`.

## Files read

- README.md
- general/general.md
- python/development-environment.md
- typescript/development-environment.md
- typescript/stack-choices.md

## Candidates

In **disposition**: `new` (a new atom was written; the note names other repos that attest it), `merged` (added as a source to an existing atom), `skipped` (no atom; the note says why).

| source | disposition | atom | note |
|---|---|---|---|
| typescript/stack-choices.md, whole file | new | code/existing-stack-before-preferred-stack |  |
| python/development-environment.md, pytest markers | new | testing/mark-slow-tests-and-leave-them-out-of-quick-runs | also from Eccentric-Quality-Solutions/udm-vpn-monitor |
| python/development-environment.md, second bullet; typescript/development-environment.md, first two bullets | merged | tooling/one-runtime-version-everywhere |  |
| python/development-environment.md, first bullet | merged | tooling/use-the-projects-package-manager |  |
| general/general.md | skipped | | ignore files and line endings; too small for an atom |
| python/development-environment.md, linter, sorter, test libraries, formatter settings | skipped | | preferred tools; an adopter can put them in code/existing-stack-before-preferred-stack |
| typescript/development-environment.md, all but version pinning | skipped | | preferred tools, as above |
