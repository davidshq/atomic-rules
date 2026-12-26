#!/usr/bin/env python3
"""Check that every adopted rule and skill is in place, and that Claude Code loads them.

Usage:
    check_adopted.py <repo-root>           check the files only; needs no agent tool
    check_adopted.py <repo-root> --live    also start a throwaway Claude Code session and
                                           compare what it loaded with what it should load
    check_adopted.py <repo-root> --hook    check the files only, for a SessionStart hook: silent
                                           when all is well, else a warning for the user and the agent

The live session's only prompt is blocked by a hook, so it calls no model and costs nothing.

Exit code 1 when there is a problem; --hook always exits 0. Needs PyYAML.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

MAX_HOPS = 4  # how deep Claude Code follows imports
IMPORT = re.compile(r"(?:^|\s)@([^\s`]+)")


def imports(path: Path) -> list[Path]:
    """Return the files a rules file imports, ignoring code spans, code blocks and comments."""
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"```.*?```|<!--.*?-->|`[^`\n]*`", "", text, flags=re.S)
    return [(path.parent / Path(name).expanduser()).resolve() for name in IMPORT.findall(text)]


def reachable(start: Path) -> set[Path]:
    """Return the existing files Claude Code reaches from start within its import limit."""
    seen: set[Path] = set()
    layer = {start.resolve()}
    for _ in range(MAX_HOPS + 1):
        layer = {path for path in layer if path.is_file()} - seen
        seen |= layer
        layer = {target for path in layer for target in imports(path)}
    return seen


def check_files(root: Path) -> tuple[list[str], set[Path], set[str]]:
    """Return the problems found, the rules files that should load, and the skills that should."""
    import yaml  # here, so that --hook can report that it is missing

    problems: list[str] = []
    agents = root / ".agents"
    index = agents / "atoms.md"
    rules = {root / "CLAUDE.md", root / "AGENTS.md", index}
    for path in sorted(rules):
        if not path.is_file():
            problems.append(f"{path.relative_to(root)} is missing")
    index_text = index.read_text(encoding="utf-8") if index.is_file() else ""

    manifest = yaml.safe_load((agents / "atoms.yaml").read_text(encoding="utf-8"))
    # An entry is "<number> <id>", or the id alone.
    ids = [(entry["id"] if isinstance(entry, dict) else entry).split()[-1] for entry in manifest["atoms"]]
    for atom in ids:
        rule = agents / "atoms" / f"{atom}.md"
        skill = agents / "skills" / atom.split("/")[-1] / "SKILL.md"
        marker = f"<!-- atom: {atom} - "
        if rule.is_file():
            rules.add(rule)
            if marker not in rule.read_text(encoding="utf-8"):
                problems.append(f"{rule.relative_to(root)} has no marker for {atom}")
        elif skill.is_file() and marker in skill.read_text(encoding="utf-8"):
            if f"`{skill.relative_to(root).as_posix()}`" not in index_text:
                problems.append(f"{atom} is a skill, but .agents/atoms.md does not list it")
        elif f"atoms/{atom}.md" not in index_text.partition("## Guards to install by hand")[2]:
            problems.append(f"{atom} is in the manifest but is not rendered")

    for path in sorted((agents / "atoms").rglob("*.md")):
        if path.relative_to(agents / "atoms").as_posix()[:-len(".md")] not in ids:
            problems.append(f"{path.relative_to(root)} is not in the manifest")
    if index.is_file():
        for path in imports(index):
            if not path.is_file():
                problems.append(f".agents/atoms.md imports a missing file: {path.name}")
    reached = reachable(root / "CLAUDE.md")
    for path in sorted(rules):
        if path.is_file() and path.resolve() not in reached:
            problems.append(f"{path.relative_to(root)} is not reached by the imports from CLAUDE.md")

    skills = {path.parent.name for path in (agents / "skills").glob("*/SKILL.md")}
    for name in sorted(skills):
        if not (root / ".claude" / "skills" / name / "SKILL.md").is_file():
            problems.append(f"skill {name} is not visible under .claude/skills")
    return problems, rules, skills


def check_live(root: Path, rules: set[Path], skills: set[str]) -> list[str]:
    """Start a throwaway Claude Code session and return what it failed to load."""
    user_rules = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "CLAUDE.md"
    expected = {path.resolve() for path in rules}
    if user_rules.is_file():
        expected.add(user_rules.resolve())

    with tempfile.TemporaryDirectory() as folder:
        # One file for each load, because these hooks run at the same time.
        record = f"cat > \"$(mktemp '{folder}/XXXXXXXX')\""
        # The loads are reported in the background: wait for them, 10 seconds at most.
        block = (f"for i in $(seq 50); do [ $(ls '{folder}' | wc -l) -ge {len(expected)} ] && break; "
                 "sleep 0.2; done; sleep 0.2; "
                 "echo '{\"decision\": \"block\", \"reason\": \"load check\"}'")
        settings = {"hooks": {
            "InstructionsLoaded": [{"hooks": [{"type": "command", "command": record}]}],
            "UserPromptSubmit": [{"hooks": [{"type": "command", "command": block}]}],
        }}
        command = ["claude", "-p", "load check", "--settings", json.dumps(settings),
                   "--setting-sources", "project", "--strict-mcp-config",
                   "--no-session-persistence", "--output-format", "stream-json", "--verbose"]
        try:
            run = subprocess.run(command, cwd=root, timeout=40,
                                 stdin=subprocess.DEVNULL, capture_output=True, text=True)
        except FileNotFoundError:
            return ["could not check the live load: `claude` is not on the PATH"]
        except subprocess.TimeoutExpired:
            return ["could not check the live load: the session did not finish in 40 seconds"]
        loaded = {Path(json.loads(path.read_text(encoding="utf-8"))["file_path"]).resolve()
                  for path in Path(folder).iterdir()}

    if not loaded:
        return [f"could not check the live load: nothing was reported (exit {run.returncode})"]
    problems = []
    for path in sorted(expected - loaded):
        name = path.relative_to(root) if path.is_relative_to(root) else "the user's own CLAUDE.md"
        problems.append(f"Claude Code did not load {name}")
    events = [json.loads(line) for line in run.stdout.splitlines() if line.startswith("{")]
    found = {name for event in events if event.get("subtype") == "init"
             for name in event.get("skills") or []}
    problems += [f"Claude Code did not find the skill {name}" for name in sorted(skills - found)]
    return problems


def main() -> int:
    """Run the checks and report."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("root", type=Path, help="the repo's root folder")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--live", action="store_true", help="also check a real Claude Code session")
    mode.add_argument("--hook", action="store_true", help="check the files, reporting as a hook does")
    args = parser.parse_args()

    root = args.root.resolve()
    if args.hook:
        try:
            problems = check_files(root)[0]
        except Exception as error:  # a hook must report a failure, not crash
            problems = [f"the check could not run: {type(error).__name__}: {error}"]
        if problems:
            text = "Rules check: " + "; ".join(problems)
            print(json.dumps({"systemMessage": text, "hookSpecificOutput": {
                "hookEventName": "SessionStart",
                "additionalContext": text + ". Tell the user, and read any missing rules file."}}))
        return 0

    problems, rules, skills = check_files(root)
    if args.live:
        problems += check_live(root, rules, skills)
    for problem in problems:
        print(f"ERROR {problem}")
    print(f"{len(rules)} rules files and {len(skills)} skills expected, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
