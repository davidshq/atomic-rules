#!/usr/bin/env python3
"""Check every atom in the library and rebuild INDEX.md.

An atom is a markdown file ``atoms/<domain>/<slug>.md``, or ``atoms/<domain>/<group>/<slug>.md`` in a
domain split into groups. Its id is ``<domain>/<slug>`` either way. What the user starts by name is in
``commands/<slug>.md``, and what the agent starts itself is in ``skills/<slug>.md``. The format is
described in ``references/atom-format.md`` of this skill.

Usage:
    check_library.py <library-root>            check, then write INDEX.md
    check_library.py <library-root> --check    check only, write nothing
    check_library.py <library-root> --fix      first rewrite frontmatter and sources into the
                                               canonical style
                                               (--check and --fix cannot be combined)

The frontmatter of every atom must be in one canonical style: the fields in the order
atom-format.md gives, lists of atom ids (LINK_FIELDS) as an indented block with one id per
row, other lists of plain values on one line (`tags: [a, b]`) unless that line would pass 120
characters, then as an indented block, an empty list as `[]`, `params` as an indented block,
and strings quoted only where YAML needs it. The `sources` list is not in the frontmatter: it
is a YAML code block in `## Sources`, the atom's last section, in the same style. An atom in
any other style is an error; --fix rewrites it, moves `sources` out of the frontmatter if it is
there, and never touches the rest of the body.

The body is checked against the part of the "House style" in atom-format.md that a program
can check: section order, ASCII punctuation, line length, the list in `## In other rule sets`
(errors) and word choice (warnings).
Those are fixed by hand.

Every atom has a `number` that no other atom has or had. --fix gives one to each atom without it,
taken from atoms/next-number, which holds the first number never used.

Every link to an atom in START-HERE.md, the hand-written short list, must lead to a file.

Exit code 1 when an atom, atoms/next-number or START-HERE.md has an error. Warnings do not fail the run. Under GitHub
Actions, errors and warnings are also printed as annotations on the files.

The canonical style is what PyYAML 6.0 writes, so the checker needs PyYAML 6.0.x
(`pip install "pyyaml==6.0.*"`); another version may quote values differently.
"""

from __future__ import annotations

import argparse
import datetime
import os
import re
import sys
from pathlib import Path

import yaml

KINDS = {
    "rule": "## Rule",
    "pattern": "## Rule",
    "guard": "## Check",
    "command": "## Steps",
    "skill": "## Steps",
}
FOLDER_KINDS = {"commands": "command", "skills": "skill"}  # flat folders beside atoms/, one kind in each
SCOPES = {"universal", "stack", "personal", "repo"}
STATUSES = {"draft", "reviewed"}
ORIGINS = {"user", "agent", "vendored", "unknown"}
BACKINGS = {"incident", "stated"}
REQUIRED = ("number", "id", "title", "kind", "summary", "scope", "status", "sources")
LINK_FIELDS = ("requires", "conflicts", "related", "enforced_by")
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ATOM_LINK = re.compile(r"\]\(((?:atoms|commands|skills)/[^)#\s]+)")
PARAM = re.compile(r"\{\{\s*([a-z0-9_]+)\s*\}\}")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
NEXT_NUMBER = "atoms/next-number"  # the first number never given to an atom
SOURCES_HEADING = "\n## Sources\n"
SOURCES_BLOCK = re.compile(r"\s*```yaml\n(.*\n)```\s*", re.S)

# The canonical order of the fields, as atom-format.md lists them. A field not
# listed here keeps its place after these.
FIELD_ORDER = (
    "number", "id", "title", "kind", "summary", "scope", "applies_to", "tags", "params",
    "requires", "conflicts", "related", "enforced_by", "status",
)
OTHER_SETS_HEADING = "## In other rule sets"
SECTIONS_AFTER_PAYLOAD = (
    "## Why", "## Seen in practice", "## Variants", "## Notes", "## Further reading", OTHER_SETS_HEADING,
)
OTHER_SET = re.compile(r"- \[([\w.-]+/[\w.-]+)\]\(([^)\s]+)\)(?: \((part|opposite)\))?((?s:.*))")
OPPOSITE_TEXT = re.compile(r":\s(?s:.+)\.")
QUOTE = re.compile(r"(?:,\s[^\":]+)?:\s+\"[^\"]+\"")  # what the file is, if it is about something else; the quote
MAX_BODY_LINE = 110  # outside code blocks and tables, link addresses not counted

# The house style's one word per concept: (pattern, what to write instead).
WORDS = [
    (re.compile(r"\brepositor(?:y|ies)\b", re.I), "repo"),
    (re.compile(r"\bPRs?\b"), "pull request"),
    (re.compile(r"\bhelper agents?\b", re.I), "subagent"),
    (re.compile(r"\b(?:front|back)-end\b", re.I), "frontend or backend"),
    (re.compile(r"\bfront matter\b", re.I), "frontmatter"),
    (re.compile(r"\b(?:allow|deny)-list", re.I), "allowlist or denylist"),
    (re.compile(r"\b(?:\w+n't|(?:it|that|there)'s|(?:you|they|we)'(?:re|ll|ve))\b", re.I),
     "the words in full"),
    (re.compile(r"\b(?:e\.g|i\.e)\.", re.I), "for example, or that is"),
]
YAML_SERIES = "6.0."  # the PyYAML series whose output defines the canonical style
MAX_LINE = 120  # a list whose one-line form is longer goes in block style; LINK_FIELDS always do
SOURCE_ORDER = ("repo", "commit", "path", "locator", "origin", "backed_by", "date")

# Text that should not reach a shared library: a home folder, a Windows user
# folder, an e-mail address, or something shaped like a key.
PRIVATE = [
    (re.compile(r"(/home/|/Users/)[A-Za-z0-9._-]+"), "a home folder path"),
    (re.compile(r"[A-Za-z]:\\Users\\"), "a Windows user folder"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), "an e-mail address"),
    (re.compile(r"\b(sk-|ghp_|xox[bp]-|AKIA)[A-Za-z0-9_-]{8,}"), "something shaped like a key"),
]


def load(path: Path) -> tuple[dict | None, str, str]:
    """Return an atom's fields, its body, and an error message if any."""
    return parse(path.read_text(encoding="utf-8"))


def parse(text: str) -> tuple[dict | None, str, str]:
    """Split an atom's text into its fields, its body, and an error message if any.

    The list in `## Sources` becomes the field `sources`, and the body comes back without
    that section.
    """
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
    body = text[end + 4:]
    start = body.rfind(SOURCES_HEADING)
    if start == -1:
        return meta, body, ""
    if "sources" in meta:
        return None, text, "`sources` is both in the frontmatter and in `## Sources`"
    block = SOURCES_BLOCK.fullmatch(body[start + len(SOURCES_HEADING):])
    if not block:
        return None, text, "`## Sources` must be the last section and hold one ```yaml block only"
    try:
        meta["sources"] = yaml.safe_load(block.group(1))
    except yaml.YAMLError as error:
        return None, text, f"`## Sources` is not valid YAML: {error}"
    return meta, body[:start].rstrip() + "\n", ""


def normalize(value):
    """Return the value with ISO date strings turned into dates, recursively.

    The canonical style writes a date unquoted, as the template does, so a quoted
    date and an unquoted one count as the same value.
    """
    if isinstance(value, str) and DATE.match(value):
        try:
            return datetime.date.fromisoformat(value)
        except ValueError:
            return value
    if isinstance(value, list):
        return [normalize(item) for item in value]
    if isinstance(value, dict):
        return {key: normalize(item) for key, item in value.items()}
    return value


def scalar(value) -> str:
    """Write one value in YAML flow style on one line, quoted only if needed."""
    text = yaml.safe_dump(value, default_flow_style=True, allow_unicode=True, width=10**9)
    if text.endswith("\n...\n"):
        text = text[: -len("\n...\n")]
    return text.strip()


def ordered(mapping: dict, order: tuple[str, ...]) -> list[str]:
    """Return a mapping's keys: those named in order first, then the rest as they are."""
    return [k for k in order if k in mapping] + [k for k in mapping if k not in order]


def canonical_frontmatter(meta: dict) -> str:
    """Render frontmatter in the library's one style (see the module docstring)."""
    meta = {key: value for key, value in normalize(meta).items() if key != "sources"}
    lines: list[str] = []
    for key in ordered(meta, FIELD_ORDER):
        value = meta[key]
        if isinstance(value, list) and value and (
                key in LINK_FIELDS or len(f"{key}: {scalar(value)}") > MAX_LINE):
            lines.append(f"{key}:")
            lines += [f"  - {scalar(item)}" for item in value]
        elif isinstance(value, dict) and value:
            lines.append(f"{key}:")
            lines += [f"  {field}: {scalar(item)}" for field, item in value.items()]
        else:
            lines.append(f"{key}: {scalar(value)}")
    return "\n".join(lines) + "\n"


def canonical_sources(sources) -> str:
    """Render the YAML of `## Sources` in the library's one style."""
    sources = normalize(sources)
    if not isinstance(sources, list) or not sources:
        return scalar(sources) + "\n"
    lines: list[str] = []
    for source in sources:
        if not isinstance(source, dict) or not source:
            lines.append(f"- {scalar(source)}")
            continue
        for number, field in enumerate(ordered(source, SOURCE_ORDER)):
            lead = "- " if number == 0 else "  "
            lines.append(f"{lead}{field}: {scalar(source[field])}")
    return "\n".join(lines) + "\n"


def canonical_text(meta: dict, body: str) -> str:
    """Return the whole atom with its frontmatter and sources in the canonical style."""
    text = "---\n" + canonical_frontmatter(meta) + "---" + body
    if "sources" in meta:
        text = (text.rstrip() + "\n" + SOURCES_HEADING + "\n```yaml\n"
                + canonical_sources(meta["sources"]) + "```\n")
    return text


def prose_lines(body: str) -> list[str]:
    """Return the body's lines without its fenced code blocks."""
    lines: list[str] = []
    fenced = False
    for line in body.split("\n"):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced:
            lines.append(line)
    return lines


def check_other_sets(rel: str, meta: dict, body: str, root: Path) -> tuple[list[str], int]:
    """Check the list in `## In other rule sets`: its form, its order, and its links to files.

    Return the errors, and how many matches of a draft lack their quote or link line 1. In a
    reviewed atom those are errors.
    """
    if f"\n{OTHER_SETS_HEADING}\n" not in body:
        return [], 0
    sources = source_repos(meta)
    old_form = 0
    section = re.split(r"\n## ", body.split(f"\n{OTHER_SETS_HEADING}\n", 1)[1])[0].strip()
    errors: list[str] = []
    order: list[tuple[int, str]] = []
    for item in re.split(r"\n(?=\S)", section):
        match = OTHER_SET.fullmatch(item)
        form = OPPOSITE_TEXT if match and match[3] == "opposite" else QUOTE
        if not match or not form.fullmatch(match[4]) and (match[4] or match[3] == "opposite"):
            errors.append(f"`{OTHER_SETS_HEADING}`: not in the form atom-format.md gives: {item[:60]!r}")
            continue
        name, link, kind, text = match.groups()
        order.append(({None: 0, "part": 1, "opposite": 2}[kind], name.lower()))
        faults = [] if text else [f"{name} has no quote"]
        if link.endswith("#L1"):
            faults.append(f"{name} links line 1, not the line that holds the rule")
        if meta.get("status") == "reviewed":
            errors += [f"`{OTHER_SETS_HEADING}`: {fault}" for fault in faults]
        elif faults:
            old_form += 1
        if name in sources:
            errors.append(f"`{OTHER_SETS_HEADING}`: {name} is already in `## Sources`")
        if not link.startswith("https://") and not (root / rel).parent.joinpath(link).is_file():
            errors.append(f"`{OTHER_SETS_HEADING}`: no such file: {link}")
    if len({name for _, name in order}) != len(order):
        errors.append(f"`{OTHER_SETS_HEADING}`: a rule set is listed twice")
    if order != sorted(order):
        errors.append(f"`{OTHER_SETS_HEADING}`: list the same rule first, then parts, then opposites, by name")
    return errors, old_form


def check_style(meta: dict, body: str) -> tuple[list[str], list[str]]:
    """Check the mechanical part of the house style in atom-format.md."""
    errors: list[str] = []
    warnings: list[str] = []
    prose = prose_lines(body)

    headings = [line.rstrip() for line in prose if re.match(r"#{1,6} ", line)]
    allowed = (KINDS.get(meta.get("kind")), *SECTIONS_AFTER_PAYLOAD)
    for heading in headings:
        if heading not in allowed:
            errors.append(f"`{heading}` is not a section of this kind of atom")
    known = [heading for heading in headings if heading in allowed]
    if known != [heading for heading in allowed if heading in known]:
        errors.append("each section appears once, in the order " + ", ".join(filter(None, allowed)))

    for line in prose:
        line = re.sub(r"\]\([^)\s]*\)", "]()", line)
        if len(line) > MAX_BODY_LINE and not line.lstrip().startswith("|"):
            errors.append(f"a line is {len(line)} characters, over {MAX_BODY_LINE}: {line[:40]!r}...")

    title, summary = str(meta.get("title") or ""), str(meta.get("summary") or "")
    params = meta.get("params") if isinstance(meta.get("params"), dict) else {}
    if title.endswith("."):
        errors.append("`title` ends with a period")
    if summary and not summary.endswith("."):
        errors.append("`summary` does not end with a period")
    for name, text in params.items():
        text = str(text or "")
        if text.endswith(".") or re.match(r"[A-Z][a-z]", text):
            errors.append(f"param `{name}`: describe it with no capital and no final period")
    if str(meta.get("id")).split("/")[0] in (meta.get("tags") or []):
        errors.append("a tag repeats the atom's domain")

    # A symbol shown as itself, alone in backticks, may be non-ASCII.
    text = "\n".join([title, summary, *map(str, params.values()), body])
    odd = sorted(set(re.findall(r"[^\x00-\x7F]", re.sub(r"`[^\x00-\x7F]`", "", text))))
    if odd:
        errors.append(f"non-ASCII characters: {' '.join(odd)}")

    # Quoted words, code, link addresses and linked repo names are left alone.
    words = "\n".join([title, summary, *map(str, params.values()), *prose])
    words = re.sub(r"\[[\w.-]+/[\w.-]+\]\([^)\s]*\)", "", words)
    words = re.sub(r"\]\(https?://[^)\s]*\)", "]()", words)
    words = re.sub(r"`[^`]*`|\"[^\"]*\"", "", words)
    for pattern, instead in WORDS:
        for found in sorted(set(pattern.findall(words))):
            warnings.append(f"house style: {found!r}; write {instead}")
    return errors, warnings


def id_of(rel: str) -> str:
    """Return the id that an atom's path gives it: its domain and slug, without the group."""
    parts = rel.removeprefix("atoms/")[:-len(".md")].split("/")
    return "/".join([parts[0], parts[-1]]) if len(parts) > 1 else parts[0]


def check_places(rels: list[str]) -> list[tuple[str, str]]:
    """Return (file, message) for each id used twice, and each atom outside the groups of its domain."""
    found: list[tuple[str, str]] = []
    grouped = {rel.split("/")[1] for rel in rels if rel.count("/") == 3}
    first: dict[str, str] = {}
    for rel in rels:
        other = first.setdefault(id_of(rel), rel)
        if other != rel:
            found.append((rel, f"has the same id as {other}; a slug is used once in a domain"))
        if rel.count("/") == 2 and rel.split("/")[1] in grouped:
            found.append((rel, f"`{rel.split('/')[1]}` is split into groups; move the atom into one of them"))
    return found


def check_atom(rel: str, meta: dict, body: str) -> tuple[list[str], list[str]]:
    """Return the errors and the warnings of one atom."""
    errors: list[str] = []
    warnings: list[str] = []
    for field in REQUIRED:
        if not meta.get(field):
            errors.append(f"missing `{field}`" + ("; run with --fix" if field == "number" else ""))
    if meta.get("number") and not valid_number(meta["number"]):
        errors.append(f"`number` is {meta['number']!r}, not a whole number above 0")
    expected_id = id_of(rel)
    if meta.get("id") != expected_id:
        errors.append(f"`id` is {meta.get('id')!r}, but the path says {expected_id!r}")
    parts = rel.removeprefix("atoms/")[:-len(".md")].split("/")
    for part in parts:
        if not SLUG.match(part):
            errors.append(f"`{part}` is not lowercase-with-hyphens")
    folder = rel.split("/")[0]
    if folder in FOLDER_KINDS and len(parts) != 2:
        errors.append(f"a {FOLDER_KINDS[folder]} lives at {folder}/<slug>.md")
    elif len(parts) not in (2, 3):
        errors.append("an atom lives at atoms/<domain>/<slug>.md or atoms/<domain>/<group>/<slug>.md")

    kind = meta.get("kind")
    if kind not in KINDS:
        errors.append(f"`kind` must be one of {sorted(KINDS)}")
    elif folder in FOLDER_KINDS and kind != FOLDER_KINDS[folder]:
        errors.append(f"`kind` is {kind}, but {folder}/ holds only the kind {FOLDER_KINDS[folder]}")
    elif folder == "atoms" and kind in FOLDER_KINDS.values():
        errors.append(f"a {kind} lives in {kind}s/, not in atoms/")
    elif KINDS[kind] not in body:
        errors.append(f"a {kind} needs a `{KINDS[kind]}` section")
    if "## Why" not in body:
        errors.append("needs a `## Why` section")
    if meta.get("scope") not in SCOPES:
        errors.append(f"`scope` must be one of {sorted(SCOPES)}")
    if not isinstance(meta.get("applies_to") or [], list):
        errors.append("`applies_to` must be a list, such as `[react]`")
    if meta.get("scope") == "stack" and not meta.get("applies_to"):
        errors.append("`scope: stack` needs `applies_to`")
    if "git" in (meta.get("applies_to") or []):
        errors.append("`applies_to` lists git, which every adopter is assumed to use")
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

    repos = source_repos(meta)
    if meta.get("scope") == "repo" and len(repos) > 1:
        warnings.append(f"`scope: repo`, but {len(repos)} repos are sources; consider `universal` or `stack`")

    declared = set((meta.get("params") or {}).keys())
    used = set(PARAM.findall(body))
    for name in sorted(used - declared):
        errors.append(f"`{{{{{name}}}}}` is used but not listed in `params`")
    for name in sorted(declared - used):
        warnings.append(f"param `{name}` is listed but never used")

    summary = str(meta.get("summary") or "")
    if len(summary) > 160:
        warnings.append(f"`summary` is {len(summary)} characters; keep it under 160")
    frontmatter = canonical_frontmatter(meta)
    source_text = canonical_sources(sources)
    for pattern, what in PRIVATE:
        if pattern.search(frontmatter):
            warnings.append(f"the frontmatter holds {what}")
        if pattern.search(source_text):
            warnings.append(f"`## Sources` holds {what}")
        if pattern.search(body):
            warnings.append(f"the body holds {what}")
    style_errors, style_warnings = check_style(meta, body)
    return errors + style_errors, warnings + style_warnings


def valid_number(value) -> bool:
    """Say whether a value can be an atom's number."""
    return type(value) is int and value > 0


def read_next_number(root: Path) -> int | None:
    """Return the first number never given to an atom, or None when the file does not say."""
    path = root / NEXT_NUMBER
    text = path.read_text(encoding="utf-8").strip() if path.is_file() else ""
    return int(text) if re.fullmatch(r"[1-9][0-9]*", text) else None


def assign_numbers(root: Path, metas: list[dict]) -> None:
    """Number the atoms that have no number, and move atoms/next-number past every number in use."""
    used = [meta["number"] for meta in metas if valid_number(meta.get("number"))]
    before = read_next_number(root)
    following = max([before or 1, *(number + 1 for number in used)])
    for meta in metas:
        if meta.get("number") is None:
            meta["number"] = following
            following += 1
    if following != before:
        (root / NEXT_NUMBER).write_text(f"{following}\n", encoding="utf-8")


def check_numbers(root: Path, atoms: dict[str, dict], paths: dict[str, str]) -> list[tuple[str, str]]:
    """Return (file, message) for each number used twice, and for a wrong atoms/next-number."""
    owners: dict[int, list[str]] = {}
    for atom_id, meta in atoms.items():
        if valid_number(meta.get("number")):
            owners.setdefault(meta["number"], []).append(atom_id)
    found = [(paths[atom_id], f"`number` {number} is also used by "
              f"{', '.join(i for i in ids if i != atom_id)}; delete the line from the newer atom and "
              "run with --fix")
             for number, ids in owners.items() if len(ids) > 1 for atom_id in ids]
    following = read_next_number(root)
    if following is None:
        found.append((NEXT_NUMBER, "missing, or not a whole number above 0; restore it from git"))
    elif owners and following <= max(owners):
        found.append((NEXT_NUMBER, f"is {following}, but {max(owners)} is in use; run with --fix"))
    return found


def source_repos(meta: dict) -> set[str]:
    """Return the repos an atom names as its sources."""
    return {str(s["repo"]) for s in meta.get("sources") or [] if isinstance(s, dict) and s.get("repo")}


def index_line(meta: dict, path: str, show_kind: bool = True) -> str:
    """Return an atom's line in INDEX.md."""
    repos = source_repos(meta)
    facts = [str(meta.get("number")), *([str(meta.get("kind"))] if show_kind else []), str(meta.get("scope"))]
    if meta.get("applies_to"):
        facts.append("+".join(map(str, meta["applies_to"])))
    facts.append(f"{len(repos)} repo{'s' if len(repos) != 1 else ''}")
    if meta.get("status") == "draft":
        facts.append("draft")
    return f"- [{meta.get('title')}]({path}): {meta.get('summary')} ({', '.join(facts)})"


def render_index(atoms: dict[str, dict], paths: dict[str, str]) -> str:
    """Render INDEX.md: commands and skills, then the atoms by domain and group, then links by stack.

    Atoms with `scope: repo` are left out of both and listed last, grouped by source repo.
    """
    out = [
        "# Index of atoms",
        "",
        "Written by `check_library.py`. Do not edit by hand.",
        "",
        f"{len(atoms)} atoms. The number in parentheses after a summary is the atom's own, and never changes.",
        "",
    ]
    shared = [i for i in sorted(atoms) if atoms[i].get("scope") != "repo"]
    for folder, intro in (("commands", "The user starts these by name, such as `/{}`. The agent never starts one."),
                          ("skills", "The agent starts these itself when the occasion comes up.")):
        ids = [i for i in shared if paths[i].startswith(f"{folder}/")]
        if ids:
            out += ["", f"## {folder}", "", intro.format(ids[0].split("/")[1]), ""]
            out += [f"- `{i.split('/')[1]}`: " + index_line(atoms[i], paths[i], show_kind=False)[2:] for i in ids]
    domain = group = None
    for atom_id in sorted((i for i in shared if paths[i].startswith("atoms/")), key=lambda i: paths[i].split("/")):
        meta = atoms[atom_id]
        folders = paths[atom_id].split("/")[1:-1]
        if folders[0] != domain:
            domain, group = folders[0], None
            out += ["", f"## {domain}", ""]
        if folders[1:] and folders[1] != group:
            out += [f"### {domain}/{folders[1]}", ""] if group is None else ["", f"### {domain}/{folders[1]}", ""]
            group = folders[1]
        out.append(index_line(meta, paths[atom_id]))

    stacks: dict[str, list[str]] = {}
    for atom_id in shared:
        for stack in atoms[atom_id].get("applies_to") or []:
            stacks.setdefault(str(stack), []).append(atom_id)
    out += ["", "## By stack", "",
            "The atoms that need a certain language, OS, tool or kind of project, by each value of",
            "`applies_to`. An atom that names several is listed under each."]
    for stack in sorted(stacks):
        out += ["", f"### {stack}", ""]
        out += [f"- [{atoms[i].get('title')}]({paths[i]}) ({i.split('/')[0]})" for i in stacks[stack]]

    by_repo: dict[str, list[str]] = {}
    for atom_id in sorted(set(atoms) - set(shared)):
        for repo in source_repos(atoms[atom_id]):
            by_repo.setdefault(repo, []).append(atom_id)
    if by_repo:
        out += ["", "## From one repo", "",
                "Atoms that rest on a design decision one repo made, by that repo. They are not in the lists",
                "above. Look here when your project is like one of these."]
    for repo in sorted(by_repo):
        out += ["", f"### {repo}", ""]
        for atom_id in by_repo[repo]:
            meta = atoms[atom_id]
            facts = [str(meta.get("number")), str(meta.get("kind"))]
            if meta.get("applies_to"):
                facts.append("+".join(map(str, meta["applies_to"])))
            if meta.get("status") == "draft":
                facts.append("draft")
            out.append(f"- [{meta.get('title')}]({paths[atom_id]}): {meta.get('summary')} ({', '.join(facts)})")
    return "\n".join(out) + "\n"


def check_start_here(root: Path) -> list[str]:
    """Return an error for each atom START-HERE.md links to that does not exist."""
    path = root / "START-HERE.md"
    if not path.is_file():
        return []
    targets = ATOM_LINK.findall(path.read_text(encoding="utf-8"))
    return [f"links to {t}, which does not exist" for t in targets if not (root / t).is_file()]


def main() -> int:
    """Check the library named on the command line and write its index."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("root", type=Path, help="the library's root folder")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="write nothing")
    mode.add_argument("--fix", action="store_true",
                      help="rewrite frontmatter and sources that are not in the canonical style")
    args = parser.parse_args()

    if not yaml.__version__.startswith(YAML_SERIES):
        print(f"warning: PyYAML {yaml.__version__} is installed; the canonical style is defined "
              f"by {YAML_SERIES}x, so style results may differ from CI", file=sys.stderr)

    folder = args.root / "atoms"
    if not folder.is_dir():
        print(f"no atoms/ folder in {args.root}", file=sys.stderr)
        return 2

    atoms: dict[str, dict] = {}
    paths: dict[str, str] = {}  # each atom's file, by its id
    bad: set[str] = set()
    problems: list[tuple[str, str, str]] = []  # (level, file, message)
    old_forms = 0  # drafts' matches in other rule sets without a quote or a real line
    loaded = [(path, *load(path)) for path in sorted(
        path for name in ("atoms", *FOLDER_KINDS) for path in (args.root / name).rglob("*.md"))]
    if args.fix:
        assign_numbers(args.root, [meta for _, meta, _, _ in loaded if meta is not None])
    for path, meta, body, error in loaded:
        rel = path.relative_to(args.root).as_posix()
        if meta is None:
            problems.append(("error", rel, error))
            bad.add(rel)
            continue
        errors, warnings = check_atom(rel, meta, body)
        set_errors, old_form = check_other_sets(rel, meta, body, args.root)
        errors += set_errors
        old_forms += old_form
        canonical = canonical_text(meta, body)
        if canonical != path.read_text(encoding="utf-8"):
            # Refuse a rewrite that would change what the atom says.
            fixed, fixed_body, _ = parse(canonical)
            if normalize(fixed) != normalize(meta) or fixed_body.rstrip() != body.rstrip():
                errors.append("frontmatter or sources not in the canonical style, and --fix cannot "
                              "rewrite it without changing its meaning; fix it by hand")
            elif args.fix:
                path.write_text(canonical, encoding="utf-8")
                print(f"fixed {rel}")
            else:
                errors.append("frontmatter or sources not in the canonical style; run with --fix")
        problems += [("error", rel, e) for e in errors]
        problems += [("warning", rel, w) for w in warnings]
        if errors:
            bad.add(rel)
        atoms[id_of(rel)] = meta
        paths[id_of(rel)] = rel

    for atom_id, meta in atoms.items():
        for field in LINK_FIELDS:
            for target in meta.get(field) or []:
                if target not in atoms:
                    problems.append(("error", paths[atom_id],
                                     f"`{field}` names {target!r}, which does not exist"))
                    bad.add(paths[atom_id])
        # What the agent follows by itself cannot depend on something only the user starts.
        for target in meta.get("requires") or []:
            if meta.get("kind") in ("rule", "pattern", "skill") and str(target).startswith("commands/"):
                problems.append(("error", paths[atom_id],
                                 f"a {meta['kind']} cannot require {target!r}: only the user starts a command"))
                bad.add(paths[atom_id])

    places = check_places([path.relative_to(args.root).as_posix() for path, *_ in loaded])
    for rel, message in places + check_numbers(args.root, atoms, paths):
        problems.append(("error", rel, message))
        bad.add(rel)

    for message in check_start_here(args.root):
        problems.append(("error", "START-HERE.md", message))
        bad.add("START-HERE.md")

    failed = len(bad)
    labels = {"error": "ERROR", "warning": "warn "}
    for level, rel, message in problems:
        print(f"{labels[level]} {rel}: {message}")
    if not problems:
        print("no problems")
    if os.environ.get("GITHUB_ACTIONS") == "true":
        for level, rel, message in problems:
            print(f"::{level} file={rel}::{message}")
    if old_forms:
        print(f"{old_forms} matches in other rule sets lack a quote or link line 1, all in drafts")
    print(f"{len(atoms)} atoms, {failed} files with errors")
    if not args.check and not failed:
        (args.root / "INDEX.md").write_text(render_index(atoms, paths), encoding="utf-8")
        print("wrote INDEX.md")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
