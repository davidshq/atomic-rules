---
number: 379
id: tooling/public-interface-changes-show-up-in-review
title: Changes to a public interface show up in review
kind: guard
summary: A generated file lists the public interface and is committed; CI fails when the code no longer matches, so each change is accepted on purpose.
scope: stack
applies_to: [typescript]
tags: [api, compatibility]
params:
  accept_command: the command that regenerates the interface file
requires: []
conflicts: []
related:
  - database/commit-a-stamped-schema-snapshot
  - testing/golden-files-change-only-on-purpose
  - docs/never-hand-edit-generated-files
  - code/keep-a-misleading-public-name-and-document-it
  - docs/code-change-updates-its-docs-in-the-same-change
enforced_by: []
status: draft
---

## Check

A tool writes the exported names, types and signatures of the public interface into a text file,
which is committed. CI generates it again and fails if the result differs.

To make an intended change, run `{{accept_command}}` and commit the file with the code. Whoever
reviews the pull request sees the change to the interface as a diff of its own. The file is never
edited by hand.

## Why

A change to a shared type can alter what outside code depends on without a word in the diff that
says "public". The file turns that into lines somebody has to read.

## Variants

The source uses API Extractor, whose reports end in `.api.md`. For a database, a committed schema
dump does the same work.

## Notes

Some interface changes come from an indirect type and surprise the author. Then the question is
whether to accept the file or to change the code; running the command without looking at the diff
defeats the guard.

## Further reading

- [The API report](https://api-extractor.com/pages/overview/demo_api_report/): how API Extractor's
  committed report shows interface changes in review.

## In other rule sets

- [alibaba/open-code-review](../../../research/60339--alibaba--open-code-review--2026-12-23.md)

## Sources

```yaml
- repo: opensearch-project/OpenSearch-Dashboards
  commit: 7a1bc7252ccf
  path: CLAUDE.md
  locator: Core API Changes
  origin: unknown
  backed_by: stated
```
