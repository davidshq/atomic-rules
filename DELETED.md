# Deleted atoms

Why each atom was deleted, newest first. Check this list before adding an atom, so that a rule the
library's owner has turned down does not come back. Its text is still in the git history.

Kept by hand since 2026-12-25; atoms deleted before that are not listed.

| No. | Atom | Deleted | Why | Covered by |
|---|---|---|---|---|
| 474 | workflow/files-may-change-while-you-work | 2026-12-27 | Both atoms say to read a file again, keep the other changes and ask on a conflict, so they were merged. | `safety/never-discard-changes-you-did-not-make` |
| 381 | tooling/bump-plugin-version | 2026-12-27 | The other atom already held it as its exception for agent plugins, so it was merged into it. | `workflow/suggest-version-bumps` |
| 363 | tooling/conventions-as-lint-rules | 2026-12-27 | It was the lint case of the general atom, so it was merged into it. | `meta/enforce-a-rule-that-text-did-not-hold` |
| 437 | web/never-restore-permissions-from-storage | 2026-12-26 | Both atoms are about not trusting stored sign-in state, so they were merged. | `web/clear-stored-auth-on-sign-out` |
| 417 | web/check-a-links-protocol-before-rendering-it | 2026-12-26 | A `javascript:` link is a case of XSS, so it was merged into the general atom. No run in the atom tests broke it, even without the atom. | `web/prevent-xss` |
| 339 | testing/test-against-a-saved-copy-of-a-website | 2026-12-26 | Both atoms say to test outside content on a saved copy, so they were merged. | `testing/no-snapshots-of-live-responses` |
| 141 | git/check-the-index-each-turn | 2026-12-26 | The other atom required it and applies at the same moment, so they were merged. | `git/read-the-diff-first` |
| 137 | docs/todo-files-hold-only-open-work | 2026-12-26 | The other atom already said that a finished to-do item moves to the archive, so it was merged into it. | `docs/archive-completed-work` |
| 120 | docs/document-each-new-environment-variable | 2026-12-26 | The other atom already said it in its second paragraph, so it was merged into it. | `code/one-config-module` |
| 101 | database/classify-each-migration-before-promoting | 2026-12-26 | It was one step of the other procedure, for the same occasion, so it was merged into that step. | `commands/promote-schema` |
| 202 | react/memoize-only-after-measuring | 2026-12-26 | One bullet in the general atom does the same work: with it, no run in the atom tests memoized. | `code/measure-before-optimizing` |
| 424 | web/e2e-asserts-real-visibility | 2026-12-26 | It tests for the failure that the other atom says to look for, so the two were merged. | `web/check-rendered-visibility` |
| 11 | bash/no-bare-tests-or-increments-under-set-e | 2026-12-26 | Both atoms are about what `set -e` does unexpectedly, so they were merged. | `bash/know-where-set-e-does-not-stop` |
| 6 | bash/give-commands-that-can-hang-a-timeout | 2026-12-26 | The general atom already gave the shell command, so it was merged into it. | `code/network-timeouts` |
| 17 | bash/temporary-files-come-from-mktemp | 2026-12-26 | It said little that the general atom does not, so it was merged into it. | `code/temporary-files` |
| 408 | typescript/no-type-error-suppression-at-all | 2026-12-25 | ESLint can enforce it (ban-ts-comment). The owner chose the milder form, `@ts-expect-error` with a reason. | `typescript/eslint-and-prettier` |
| 407 | typescript/no-non-null-assertions | 2026-12-25 | ESLint reports it (no-non-null-assertion), just use ESLint. | `typescript/eslint-and-prettier` |
| 404 | typescript/expect-type-errors-do-not-ignore-them | 2026-12-25 | ESLint reports it (ban-ts-comment), just use ESLint. | `typescript/eslint-and-prettier` |
| 402 | typescript/const-and-strict-equality | 2026-12-25 | ESLint reports it (prefer-const, no-var, eqeqeq), just use ESLint. | `typescript/eslint-and-prettier` |
| 194 | python/lint-enforces-docstrings | 2026-12-25 | It is part of the Ruff atom now (D100 to D107). | `python/ruff` |
| 12 | bash/quote-expansions-and-build-lists-in-arrays | 2026-12-25 | ShellCheck reports it (SC2086), just use ShellCheck. | `bash/shellcheck-and-shfmt` |
| 10 | bash/never-parse-ls-or-find-output | 2026-12-25 | ShellCheck reports it (SC2045, SC2044), just use ShellCheck. | `bash/shellcheck-and-shfmt` |
| 3 | bash/declare-local-apart-from-the-command | 2026-12-25 | ShellCheck reports it (SC2155), just use ShellCheck. | `bash/shellcheck-and-shfmt` |
