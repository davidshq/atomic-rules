---
id: code/match-the-style-config-of-the-file
title: Match the style config that governs the file you touch
kind: rule
summary: Where a codebase has several styles, write new code to the linter and formatter config for that file and tree; leave older lines in their own style.
scope: universal
applies_to: []
tags: [lint, formatting, style]
params: {}
requires: []
conflicts: []
related: [writing/smallest-diff-no-churn, tooling/versioned-pre-commit-hook-installed-by-setup]
enforced_by: [tooling/versioned-pre-commit-hook-installed-by-setup]
status: draft
sources:
  - repo: o19s/quepid
    commit: 180f2b209fe1
    path: AGENTS.md
    locator: Code Style, "Agent checklist — match the linter for the file you touch"
    origin: unknown
    backed_by: stated
---

## Rule

When the codebase does not have one style, find the config that governs the file you are editing (the
formatter and linter settings for that tree and language) and write new code to it. Do not carry
habits from another part of the codebase, or from older code in the same file, into new lines. Do not
reformat older lines or unrelated sections just to make them consistent.

Write the project's style differences down where the agent reads them, especially where two languages
disagree (trailing commas required in one and forbidden in the other).

## Why

An agent's default style is an average of everything it has seen, and in a mixed codebase it picks up
whichever style is nearest. The linter config is the authority; following it keeps new code clean
without a reformatting diff.
