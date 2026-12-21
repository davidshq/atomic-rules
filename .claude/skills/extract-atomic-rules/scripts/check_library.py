#!/usr/bin/env python3
"""Check every atom in the library and rebuild INDEX.md.

An atom is a markdown file under ``atoms/<domain>/<slug>.md`` whose format is
described in ``references/atom-format.md`` of this skill.

Usage:
    check_library.py <library-root>            check, then write INDEX.md
    check_library.py <library-root> --check    check only, write nothing

Exit code 1 when an atom has an error. Warnings do not fail the run.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

KINDS = {
    "rule": "## Rule",
    "pattern": "## Rule",
    "guard": "## Check",
    "procedure": "## Steps",
}
SCOPES = {"universal", "stack", "personal"}
STATUSES = {"draft", "reviewed"}
ORIGINS = {"user", "agent", "vendored", "unknown"}
BACKINGS = {"incident", "stated"}
REQUIRED = ("id", "title", "kind", "summary", "scope", "status", "sources")
LINK_FIELDS = ("requires", "conflicts", "related", "enforced_by")
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PARAM = re.compile(r"\{\{\s*([a-z0-9_]+)\s*\}\}")

# Text that should not reach a shared library: a home folder, a Windows user
# folder, an e-mail address, or something shaped like a key.
PRIVATE = [
    (re.compile(r"(/home/|/Users/)[A-Za-z0-9._-]+"), "a home folder path"),
    (re.compile(r"[A-Za-z]:\\Users\\"), "a Windows user folder"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), "an e-mail address"),
    (re.compile(r"\b(sk-|ghp_|xox[bp]-|AKIA)[A-Za-z0-9_-]{8,}"), "something shaped like a key"),
]


def load(path: Path) -> tuple[dict | None, str, str]:
    """Return an atom's frontmatter, its body, and an error message if any."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None, text, "no frontmatter"
    end = text.find("\n---", 3)
    if end == -1:
        return None, text, "frontmatter is not closed"
    try:
        meta = yaml.safe_load(text[3:end])
    except yaml.YAMLError as error:
        return None, text, f"frontmatter is not valid YAML: {error}"
    if not isinstance(meta, dict):
        return None, text, "frontmatter is not a mapping"
    return meta, text[end + 4:], ""


def check_atom(rel: str, meta: dict, body: str) -> tuple[list[str], list[str]]:
    """Return the errors and the warnings of one atom."""
    errors: list[str] = []
    warnings: list[str] = []
    for field in REQUIRED:
        if not meta.get(field):
            errors.append(f"missing `{field}`")
    expected_id = rel[len("atoms/"):-len(".md")]
    if meta.get("id") != expected_id:
        errors.append(f"`id` is {meta.get('id')!r}, but the path says {expected_id!r}")
    for part in expected_id.split("/"):
        if not SLUG.match(part):
            errors.append(f"`{part}` is not lowercase-with-hyphens")
    if expected_id.count("/") != 1:
        errors.append("an atom lives at atoms/<domain>/<slug>.md, one folder deep")

    kind = meta.get("kind")
    if kind not in KINDS:
        errors.append(f"`kind` must be one of {sorted(KINDS)}")
    elif KINDS[kind] not in body:
        errors.append(f"a {kind} needs a `{KINDS[kind]}` section")
    if "## Why" not in body:
        errors.append("needs a `## Why` section")
    if meta.get("scope") not in SCOPES:
        errors.append(f"`scope` must be one of {sorted(SCOPES)}")
    if meta.get("scope") == "stack" and not meta.get("applies_to"):
        errors.append("`scope: stack` needs `applies_to`")
    if meta.get("status") not in STATUSES:
        errors.append(f"`status` must be one of {sorted(STATUSES)}")

    sources = meta.get("sources") or []
    if not isinstance(sources, list):
        errors.append("`sources` must be a list")
        sources = []
    for number, source in enumerate(sources, 1):
        if not isinstance(source, dict):
            errors.append(f"source {number} is not a mapping")
            continue
        for field in ("repo", "commit", "path"):
            if not source.get(field):
                errors.append(f"source {number} is missing `{field}`")
        if source.get("origin") not in ORIGINS:
            errors.append(f"source {number}: `origin` must be one of {sorted(ORIGINS)}")
        if source.get("backed_by") not in BACKINGS:
            errors.append(f"source {number}: `backed_by` must be one of {sorted(BACKINGS)}")

    declared = set((meta.get("params") or {}).keys())
    used = set(PARAM.findall(body))
    for name in sorted(used - declared):
        errors.append(f"`{{{{{name}}}}}` is used but not listed in `params`")
    for name in sorted(declared - used):
        warnings.append(f"param `{name}` is listed but never used")

    summary = str(meta.get("summary") or "")
    if len(summary) > 160:
        warnings.append(f"`summary` is {len(summary)} characters; keep it under 160")
    for pattern, what in PRIVATE:
        if pattern.search(body):
            warnings.append(f"the body holds {what}")
    return errors, warnings


def render_index(atoms: dict[str, dict]) -> str:
    """Render INDEX.md: one line per atom, grouped by domain."""
    out = [
        "# Index of atoms",
        "",
        "Written by `check_library.py`. Do not edit by hand.",
        "",
        f"{len(atoms)} atoms.",
        "",
    ]
    domain = None
    for atom_id in sorted(atoms):
        meta = atoms[atom_id]
        head = atom_id.split("/")[0]
        if head != domain:
            domain = head
            out += ["", f"## {domain}", ""]
        repos = {s.get("repo") for s in meta.get("sources") or [] if isinstance(s, dict)}
        facts = [str(meta.get("kind")), str(meta.get("scope"))]
        if meta.get("applies_to"):
            facts.append("+".join(map(str, meta["applies_to"])))
        facts.append(f"{len(repos)} repo{'s' if len(repos) != 1 else ''}")
        if meta.get("status") == "draft":
            facts.append("draft")
        out.append(f"- [{meta.get('title')}](atoms/{atom_id}.md): {meta.get('summary')} ({', '.join(facts)})")
    return "\n".join(out) + "\n"


def main() -> int:
    """Check the library named on the command line and write its index."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("root", type=Path, help="the library's root folder")
    parser.add_argument("--check", action="store_true", help="write nothing")
    args = parser.parse_args()

    folder = args.root / "atoms"
    if not folder.is_dir():
        print(f"no atoms/ folder in {args.root}", file=sys.stderr)
        return 2

    atoms: dict[str, dict] = {}
    bad: set[str] = set()
    problems: list[str] = []
    for path in sorted(folder.rglob("*.md")):
        rel = path.relative_to(args.root).as_posix()
        meta, body, error = load(path)
        if meta is None:
            problems.append(f"ERROR {rel}: {error}")
            bad.add(rel)
            continue
        errors, warnings = check_atom(rel, meta, body)
        problems += [f"ERROR {rel}: {e}" for e in errors]
        problems += [f"warn  {rel}: {w}" for w in warnings]
        if errors:
            bad.add(rel)
        atoms[rel[len("atoms/"):-len(".md")]] = meta

    for atom_id, meta in atoms.items():
        for field in LINK_FIELDS:
            for target in meta.get(field) or []:
                if target not in atoms:
                    problems.append(f"ERROR atoms/{atom_id}.md: `{field}` names {target!r}, which does not exist")
                    bad.add(f"atoms/{atom_id}.md")

    failed = len(bad)
    print("\n".join(problems) if problems else "no problems")
    print(f"{len(atoms)} atoms, {failed} with errors")
    if not args.check and not failed:
        (args.root / "INDEX.md").write_text(render_index(atoms), encoding="utf-8")
        print("wrote INDEX.md")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
