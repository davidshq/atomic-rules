---
id: tooling/one-manifest-for-packing-and-installing
title: One manifest for packing and installing
kind: rule
summary: The list of files a product ships stands in one place, and the package build, the installer, the uninstaller and the tests all read it.
scope: universal
applies_to: []
tags: [packaging, release]
params: {}
requires: []
conflicts: []
related:
  - tooling/a-package-ships-the-files-its-scripts-load
  - tooling/one-definition-of-what-gets-checked
  - code/one-constant-for-values-two-layers-share
enforced_by: []
status: draft
---

## Rule

Keep the list of shipped files in one manifest. The script that builds the package copies what the
manifest names, and the installer installs what it names. Neither has a list of its own. The
uninstaller and the test fixtures read the same file.

## Why

With two lists, a new file is added to one of them. It is then packed and never installed, or the
installer looks for a file that is not in the package.

## Notes

In the source this is a recommendation from a review, not yet carried out.

## Sources

```yaml
- repo: Eccentric-Quality-Solutions/udm-vpn-monitor
  commit: 1694599de917
  path: docs/reference/DRY_OPPORTUNITIES.md
  locator: 2. Install file manifest in two places; Highest-ROI Next Step
  origin: unknown
  backed_by: stated
```
