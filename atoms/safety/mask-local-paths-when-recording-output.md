---
number: 233
id: safety/mask-local-paths-when-recording-output
title: Mask local paths at the moment output is recorded
kind: guard
summary: The tools that record expected output replace the machine's local folder with a placeholder before writing, so no path reaches a fixture.
scope: universal
applies_to: []
tags: [privacy, fixtures, golden-files]
params: {}
requires: []
conflicts: []
related:
  - safety/nothing-private-in-the-repo
  - safety/scan-tracked-files-for-private-paths
enforced_by: []
status: draft
---

## Check

Every tool that records a program's output for comparison (the test runner, the recording scripts)
passes the text through one shared function before writing it. The function replaces the local folder
the run used with a placeholder such as `<verification>`, in each spelling the program might print it
(the full path, and on Windows its 8.3 short form). The comparison masks the same way, so a run in
another folder still matches.

## Why

Compilers and runtimes print full paths in their messages: an included file, an error location, a
program printing its own name. Masking at the source keeps the path out of every fixture, and makes the
fixtures independent of where the repo is checked out.

## Notes

Keep the masking in one module that every recorder imports. A second recorder that masks on its own
will miss a spelling.

## Further reading

- [Reproducible Builds, build path](https://reproducible-builds.org/docs/build-path/): the same problem in
  build output, where tools record the path of the source files.

## In other rule sets

- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/openspec/specs/cli-feedback/spec.md#L185) (part)

## Sources

```yaml
- repo: davidshq/qb64rust
  commit: 4511b75e40a1
  path: tools/legacy_tests/mask.py
  locator: whole file
  origin: unknown
  backed_by: stated
```
