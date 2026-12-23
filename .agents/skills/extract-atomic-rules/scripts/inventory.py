#!/usr/bin/env python3
"""List every file in a repository that instructs or constrains a coding agent.

Three tiers are reported:

  surface     a file at a location an agent tool reads by convention
              (CLAUDE.md, AGENTS.md, .cursor/rules/, .claude/skills/, ...)
  referenced  a file a surface file pulls in: an ``@path`` import, or a script
              named in a hook command of a settings file
  citing      a code or config file that names a rules file (AGENTS.md,
              CLAUDE.md, ...): usually a check that enforces a rule, such as
              a lint setting, a CI step or a script
  mentioned   a document a surface or referenced file names in passing; it may
              hold rules, so it is worth a skim

The script only reads text. It never runs anything from the repository, so it
is safe on a repo that is not trusted. Run it as ``python3 -I inventory.py``.

Usage:
    inventory.py <repo-path> [--json]
"""

from __future__ import annotations

import argparse
import difflib
import fnmatch
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

SKIP_DIRS = {
    ".git", "node_modules", "target", "dist", "build", "out", ".venv", "venv",
    "__pycache__", ".next", ".tox", ".mypy_cache", ".pytest_cache", "vendor",
    "third_party", ".gradle", ".idea",
}

# (glob over the posix path relative to the repo root, tool, kind).
# Matching is case-insensitive. The first pattern that matches wins, so the
# specific patterns come before the general ones.
PATTERNS: list[tuple[str, str, str]] = [
    # Claude Code
    ("**/.claude/skills/**", "claude-code", "skill"),
    ("**/.claude/commands/**", "claude-code", "command"),
    ("**/.claude/agents/**", "claude-code", "agent"),
    ("**/.claude/rules/**", "claude-code", "rules"),
    ("**/.claude/hooks/**", "claude-code", "hook"),
    ("**/.claude/output-styles/**", "claude-code", "output-style"),
    ("**/.claude/settings*.json", "claude-code", "settings"),
    ("**/.claude/*.md", "claude-code", "instructions"),
    ("**/.claude-plugin/**", "claude-code", "plugin"),
    ("**/hooks/hooks.json", "claude-code", "hook"),
    ("**/.mcp.json", "claude-code", "mcp"),
    ("**/CLAUDE.md", "claude-code", "instructions"),
    ("**/CLAUDE.local.md", "claude-code", "instructions"),
    ("**/SKILL.md", "agent-skills", "skill"),
    # Cross-tool
    ("**/AGENTS.md", "cross-tool", "instructions"),
    ("**/AGENT.md", "cross-tool", "instructions"),
    ("**/.agents/**", "cross-tool", "skill"),
    # Cursor
    ("**/.cursorrules", "cursor", "rules"),
    ("**/.cursor/rules/**", "cursor", "rules"),
    ("**/.cursor/commands/**", "cursor", "command"),
    ("**/.cursor/hooks.json", "cursor", "hook"),
    ("**/.cursor/hooks/**", "cursor", "hook"),
    ("**/.cursor/mcp.json", "cursor", "mcp"),
    # GitHub Copilot
    ("**/.github/copilot-instructions.md", "copilot", "instructions"),
    ("**/.github/instructions/**", "copilot", "rules"),
    ("**/.github/prompts/**", "copilot", "command"),
    ("**/.github/chatmodes/**", "copilot", "agent"),
    ("**/.github/agents/**", "copilot", "agent"),
    # Gemini, Codex
    ("**/GEMINI.md", "gemini", "instructions"),
    ("**/.gemini/**", "gemini", "settings"),
    ("**/.codex/**", "codex", "settings"),
    # Windsurf, Cline, Roo, Kilo
    ("**/.windsurfrules", "windsurf", "rules"),
    ("**/.windsurf/rules/**", "windsurf", "rules"),
    ("**/.windsurf/workflows/**", "windsurf", "command"),
    ("**/.clinerules", "cline", "rules"),
    ("**/.clinerules/**", "cline", "rules"),
    ("**/.roorules", "roo", "rules"),
    ("**/.roo/**", "roo", "rules"),
    ("**/.kilocode/**", "kilo", "rules"),
    # Others
    ("**/CONVENTIONS.md", "aider", "instructions"),
    ("**/.aider.conf.yml", "aider", "settings"),
    ("**/.continue/**", "continue", "rules"),
    ("**/.kiro/steering/**", "kiro", "rules"),
    ("**/.junie/**", "junie", "instructions"),
    ("**/.amazonq/rules/**", "amazon-q", "rules"),
    ("**/.augment/rules/**", "augment", "rules"),
    ("**/.augment-guidelines", "augment", "rules"),
    ("**/.trae/rules/**", "trae", "rules"),
    ("**/.opencode/**", "opencode", "settings"),
    ("**/opencode.json", "opencode", "settings"),
    ("**/.openhands/**", "openhands", "instructions"),
    ("**/.goosehints", "goose", "instructions"),
    ("**/replit.md", "replit", "instructions"),
    # Planning and spec tools whose config carries rules for the artifacts an agent writes.
    ("**/openspec/config.yaml", "openspec", "planning-config"),
    ("**/.specify/memory/**", "spec-kit", "planning-config"),
    # Not agent files, but they enforce rules an agent file may state.
    ("**/.pre-commit-config.yaml", "git", "adjacent-enforcement"),
    ("**/.husky/**", "git", "adjacent-enforcement"),
    ("**/.githooks/**", "git", "adjacent-enforcement"),
    ("**/lefthook.yml", "git", "adjacent-enforcement"),
]

TEXT_SUFFIXES = {
    ".md", ".mdc", ".txt", ".json", ".yml", ".yaml", ".toml", ".py", ".sh",
    ".ps1", ".js", ".mjs", ".ts", "",
}

# A frontmatter line that suggests the file was written by a tool or a third
# party, not by the repo's owner.
VENDOR_HINTS = re.compile(
    r"^\s*(generatedBy|generated_by|generator|author|license|source|upstream)\s*:\s*(.+)$",
    re.IGNORECASE | re.MULTILINE,
)
GENERATED_BANNER = re.compile(
    r"(do not edit|auto-?generated|generated by|this file is generated)", re.IGNORECASE
)

TIERS = ["surface", "referenced", "citing", "mentioned"]
# Files searched for a citation of a rules file. Markdown is left out: documents
# cite the rules everywhere, and they are covered by the "mentioned" tier.
CODE_SUFFIXES = {".py", ".sh", ".ps1", ".js", ".mjs", ".ts", ".yml", ".yaml", ".toml", ".json", ".cfg", ".ini"}
CODE_NAMES = {"justfile", "Makefile", ".gitattributes", ".editorconfig", "Dockerfile"}
# Folders whose files are history, not current enforcement: left out of the citing tier.
ARCHIVE_DIRS = {"archive", "archived", "attic", "old", "deprecated"}

IMPORT_RE = re.compile(r"(?:^|[\s(])@([~.\w][\w./\\~-]*\.\w+)")
PATHISH_RE = re.compile(r"[`\"'(\s]((?:\.{1,2}[\\/])?[\w.-]+(?:[\\/][\w.-]+)+\.\w{1,6})")
HOOK_PATH_RE = re.compile(r"[\w${}./\\~-]+\.(?:py|sh|ps1|js|mjs|ts|rb|bash)")


def match_surface(rel: str) -> tuple[str, str] | None:
    """Return (tool, kind) when the relative path is a known agent surface."""
    probe = rel.lower()
    for glob, tool, kind in PATTERNS:
        pattern = glob.lower()
        if fnmatch.fnmatchcase(probe, pattern):
            return tool, kind
        # ``**/x`` should also match ``x`` at the repo root.
        if pattern.startswith("**/") and fnmatch.fnmatchcase(probe, pattern[3:]):
            return tool, kind
    return None


def walk(root: Path):
    """Yield the repo-relative posix path of every file outside SKIP_DIRS."""
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            yield (Path(dirpath) / name).relative_to(root).as_posix()


def read_text(path: Path) -> str | None:
    """Read a file as UTF-8 text, or return None when it is binary or large."""
    try:
        if path.suffix.lower() not in TEXT_SUFFIXES or path.stat().st_size > 2_000_000:
            return None
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None


def split_frontmatter(text: str) -> tuple[str, str]:
    """Split a document into its YAML frontmatter text and its body."""
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[3:end], text[end + 4:]
    return "", text


def vendor_notes(text: str) -> list[str]:
    """Collect the signs that a file is generated or comes from a third party."""
    front, body = split_frontmatter(text)
    notes = [f"{m.group(1)}: {m.group(2).strip()[:60]}" for m in VENDOR_HINTS.finditer(front)]
    banner = GENERATED_BANNER.search(body[:600])
    if banner:
        notes.append(f"banner: {banner.group(0)}")
    return notes


def resolve(root: Path, origin_rel: str, raw: str) -> str | None:
    """Resolve a path written in a file to an existing repo-relative path."""
    cleaned = raw.replace("\\", "/")
    cleaned = re.sub(r"\$\{?CLAUDE_PROJECT_DIR\}?/?", "", cleaned).strip("\"'`")
    if cleaned.startswith("~") or cleaned.startswith("/"):
        return None
    for base in (root, (root / origin_rel).parent):
        try:
            candidate = (base / cleaned).resolve()
            candidate.relative_to(root.resolve())
        except (OSError, ValueError):
            continue
        if candidate.is_file():
            return candidate.relative_to(root.resolve()).as_posix()
    return None


def references(root: Path, rel: str, text: str) -> tuple[set[str], set[str]]:
    """Return the files a document imports or runs, and the files it mentions."""
    pulled: set[str] = set()
    mentioned: set[str] = set()
    for match in IMPORT_RE.finditer(text):
        target = resolve(root, rel, match.group(1))
        if target:
            pulled.add(target)
    if rel.lower().endswith(".json"):
        for match in HOOK_PATH_RE.finditer(text):
            target = resolve(root, rel, match.group(0))
            if target:
                pulled.add(target)
                # A hook script's neighbors (helpers, tests, a README) explain it.
                folder = (root / target).parent
                siblings = sorted(p for p in folder.iterdir() if p.is_file())
                if folder != root and len(siblings) <= 15:
                    pulled.update(p.relative_to(root).as_posix() for p in siblings)
    for match in PATHISH_RE.finditer(text):
        target = resolve(root, rel, match.group(1))
        if target and target.lower().endswith((".md", ".mdc", ".py", ".sh", ".ps1")):
            mentioned.add(target)
    return pulled, mentioned - pulled


def git(root: Path, *args: str) -> str:
    """Run a read-only git command in the repo and return its trimmed output."""
    try:
        done = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, timeout=20, check=False
        )
        return done.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def find_license(root: Path) -> str:
    """Name the repo's license from its license file's opening lines."""
    for name in ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING", "LICENCE"):
        path = root / name
        if path.is_file():
            head = path.read_text(encoding="utf-8", errors="replace")[:400]
            for key in ("MIT", "Apache", "BSD", "GNU GENERAL", "GNU LESSER", "Mozilla", "Unlicense", "ISC"):
                if key.lower() in head.lower():
                    return f"{key} ({name})"
            return f"unrecognized ({name})"
    return "none found"


def describe(root: Path, rel: str, tier: str, tool: str, kind: str, via: str = "") -> dict:
    """Build the inventory record of one file."""
    text = read_text(root / rel)
    record = {
        "path": rel, "tier": tier, "tool": tool, "kind": kind, "via": via,
        "lines": text.count("\n") + 1 if text else 0,
        "vendor_notes": vendor_notes(text) if text else [],
        "body_hash": "",
    }
    if text:
        body = split_frontmatter(text)[1]
        record["body_hash"] = hashlib.sha1(" ".join(body.split()).encode()).hexdigest()[:12]
    return record


def near_duplicates(root: Path, records: list[dict]) -> list[tuple[str, str, float]]:
    """Find pairs of markdown files whose bodies are nearly the same."""
    bodies = {}
    for record in records:
        if record["path"].lower().endswith((".md", ".mdc")) and record["lines"] > 10:
            text = read_text(root / record["path"])
            if text:
                # Compare by line: comparing by character is far too slow.
                body = split_frontmatter(text)[1]
                bodies[record["path"]] = [ln.strip() for ln in body.splitlines() if ln.strip()]
    paths = sorted(bodies)
    pairs = []
    if len(paths) > 150:
        return pairs
    for i, left in enumerate(paths):
        for right in paths[i + 1:]:
            a, b = bodies[left], bodies[right]
            if min(len(a), len(b)) / max(len(a), len(b)) < 0.6:
                continue
            matcher = difflib.SequenceMatcher(None, a, b, autojunk=False)
            if matcher.quick_ratio() > 0.7:
                ratio = matcher.ratio()
                if ratio > 0.7:
                    pairs.append((left, right, round(ratio, 2)))
    return pairs


def build(root: Path) -> dict:
    """Collect the whole inventory of a repository."""
    records: dict[str, dict] = {}
    for rel in walk(root):
        hit = match_surface(rel)
        if hit:
            records[rel] = describe(root, rel, "surface", *hit)

    # Follow imports and hook scripts until nothing new turns up.
    queue = list(records)
    mentioned: dict[str, str] = {}
    while queue:
        rel = queue.pop()
        text = read_text(root / rel)
        if not text:
            continue
        pulled, named = references(root, rel, text)
        for target in sorted(pulled):
            if target not in records:
                records[target] = describe(root, target, "referenced", "-", "imported-or-run", via=rel)
                queue.append(target)
        for target in named:
            mentioned.setdefault(target, rel)
    # Code and config that cite a rules file by name: where rules are enforced.
    rule_files = {Path(r["path"]).name for r in records.values()
                  if r["tier"] == "surface" and r["kind"] == "instructions"}
    if rule_files:
        # Whole names only: AGENTS.md must not match inside SUBAGENTS.md.
        names = "|".join(re.escape(name) for name in sorted(rule_files))
        cite = re.compile(rf"(?<![\w.-])(?:{names})(?![\w-])")
        for rel in walk(root):
            path = Path(rel)
            is_code = path.suffix.lower() in CODE_SUFFIXES or path.name in CODE_NAMES
            archived = any(part.lower() in ARCHIVE_DIRS for part in path.parts[:-1])
            if rel in records or not is_code or archived:
                continue
            text = read_text(root / rel)
            if text and cite.search(text):
                records[rel] = describe(root, rel, "citing", "-", "enforcement")

    for target, via in sorted(mentioned.items()):
        if target not in records:
            records[target] = describe(root, target, "mentioned", "-", "document", via=via)

    ordered = sorted(records.values(), key=lambda r: (TIERS.index(r["tier"]), r["path"]))
    return {
        "repo": git(root, "remote", "get-url", "origin") or str(root.name),
        "commit": git(root, "rev-parse", "HEAD"),
        "commit_date": git(root, "log", "-1", "--format=%cs"),
        "license": find_license(root),
        "files": ordered,
        "near_duplicates": near_duplicates(root, [r for r in ordered if r["tier"] != "mentioned"]),
    }


def render(inventory: dict) -> str:
    """Render the inventory as a markdown report."""
    out = [
        f"# Agent-file inventory: {inventory['repo']}",
        "",
        f"- commit: `{inventory['commit']}` ({inventory['commit_date']})",
        f"- license: {inventory['license']}",
        "",
    ]
    for tier, title in (
        ("surface", "Surface files (read by a tool by convention)"),
        ("referenced", "Referenced files (imported, or run by a hook)"),
        ("citing", "Code and config that cite a rules file (likely enforcement)"),
        ("mentioned", "Mentioned documents (skim for rules)"),
    ):
        rows = [r for r in inventory["files"] if r["tier"] == tier]
        out += [f"## {title}: {len(rows)}", ""]
        if not rows:
            out += ["None.", ""]
            continue
        out += ["| path | tool | kind | lines | notes |", "|---|---|---|---|---|"]
        for r in rows:
            notes = "; ".join(r["vendor_notes"])
            if r["via"]:
                notes = (notes + "; " if notes else "") + f"via {r['via']}"
            out.append(f"| {r['path']} | {r['tool']} | {r['kind']} | {r['lines']} | {notes} |")
        out.append("")
    out += [f"## Near-duplicate pairs: {len(inventory['near_duplicates'])}", ""]
    for left, right, ratio in inventory["near_duplicates"]:
        out.append(f"- {ratio}: {left} ~ {right}")
    total = sum(r["lines"] for r in inventory["files"] if r["tier"] in ("surface", "referenced"))
    out += ["", f"Lines in surface and referenced files: {total}"]
    return "\n".join(out)


def main() -> int:
    """Parse the command line and print the inventory."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("repo", type=Path, help="path of a local clone")
    parser.add_argument("--json", action="store_true", help="print JSON, not markdown")
    args = parser.parse_args()
    if not args.repo.is_dir():
        print(f"not a directory: {args.repo}", file=sys.stderr)
        return 2
    inventory = build(args.repo)
    print(json.dumps(inventory, indent=2) if args.json else render(inventory))
    return 0


if __name__ == "__main__":
    sys.exit(main())
