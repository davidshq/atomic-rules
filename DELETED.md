# Deleted atoms

Why each atom was deleted, newest first. Check this list before adding an atom, so that a rule the
library's owner has turned down does not come back. Its text is still in the git history.

Kept by hand since 2026-12-25; atoms deleted before that are not listed.

| No. | Atom | Deleted | Why | Covered by |
|---|---|---|---|---|
| 408 | typescript/no-type-error-suppression-at-all | 2026-12-25 | ESLint can enforce it (ban-ts-comment). The owner chose the milder form, `@ts-expect-error` with a reason. | `typescript/eslint-and-prettier` |
| 407 | typescript/no-non-null-assertions | 2026-12-25 | ESLint reports it (no-non-null-assertion), just use ESLint. | `typescript/eslint-and-prettier` |
| 404 | typescript/expect-type-errors-do-not-ignore-them | 2026-12-25 | ESLint reports it (ban-ts-comment), just use ESLint. | `typescript/eslint-and-prettier` |
| 402 | typescript/const-and-strict-equality | 2026-12-25 | ESLint reports it (prefer-const, no-var, eqeqeq), just use ESLint. | `typescript/eslint-and-prettier` |
| 194 | python/lint-enforces-docstrings | 2026-12-25 | It is part of the Ruff atom now (D100 to D107). | `python/ruff` |
| 12 | bash/quote-expansions-and-build-lists-in-arrays | 2026-12-25 | ShellCheck reports it (SC2086), just use ShellCheck. | `bash/lint-with-shellcheck-and-format-with-shfmt` |
| 10 | bash/never-parse-ls-or-find-output | 2026-12-25 | ShellCheck reports it (SC2045, SC2044), just use ShellCheck. | `bash/lint-with-shellcheck-and-format-with-shfmt` |
| 3 | bash/declare-local-apart-from-the-command | 2026-12-25 | ShellCheck reports it (SC2155), just use ShellCheck. | `bash/lint-with-shellcheck-and-format-with-shfmt` |
