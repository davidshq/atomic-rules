"""Tests for check_adopted.py: a sound repo passes, and each kind of breakage is reported."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import check_adopted
from check_adopted import check_files


class CheckFiles(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        self.write("CLAUDE.md", "@AGENTS.md\n")
        self.write("AGENTS.md", "@.agents/atoms.md\n")
        self.write(".agents/atoms.yaml", "atoms:\n  - git/one\n  - id: git/steps\n")
        self.write(".agents/atoms.md", "- One: @atoms/git/one.md\n- `.agents/skills/steps/SKILL.md`: x\n")
        self.write(".agents/atoms/git/one.md", "<!-- atom: git/one - draft -->\n")
        self.write(".agents/skills/steps/SKILL.md", "<!-- atom: git/steps - draft -->\n")
        (self.root / ".claude").mkdir()
        (self.root / ".claude/skills").symlink_to("../.agents/skills")

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def assert_problem(self, text):
        self.assertIn(text, "\n".join(check_files(self.root)[0]))

    def test_sound_repo_passes(self):
        problems, rules, skills = check_files(self.root)
        self.assertEqual(problems, [])
        self.assertEqual(len(rules), 4)
        self.assertEqual(skills, {"steps"})

    def test_entries_may_give_the_number(self):
        self.write(".agents/atoms.yaml", "atoms:\n  - 12 git/one\n  - id: 7 git/steps\n")
        self.assertEqual(check_files(self.root)[0], [])

    def test_rule_file_missing(self):
        (self.root / ".agents/atoms/git/one.md").unlink()
        self.assert_problem("git/one is in the manifest but is not rendered")
        self.assert_problem("imports a missing file: one.md")

    def test_import_inside_backticks_does_not_count(self):
        self.write(".agents/atoms.md", "- One: `@atoms/git/one.md`\n")
        self.assert_problem("one.md is not reached")

    def test_claude_md_does_not_import_agents_md(self):
        self.write("CLAUDE.md", "See AGENTS.md\n")
        self.assert_problem("AGENTS.md is not reached")

    def test_import_chain_too_deep(self):
        self.write("CLAUDE.md", "@a.md\n")
        self.write("a.md", "@b.md\n")
        self.write("b.md", "@AGENTS.md\n")
        self.assert_problem("one.md is not reached")

    def test_rule_not_in_manifest(self):
        self.write(".agents/atoms/git/old.md", "")
        self.assert_problem("old.md is not in the manifest")

    def test_skills_link_checked_out_as_a_text_file(self):
        (self.root / ".claude/skills").unlink()
        self.write(".claude/skills", "../.agents/skills")
        self.assert_problem("skill steps is not visible")

    def run_hook(self):
        run = subprocess.run([sys.executable, check_adopted.__file__, str(self.root), "--hook"],
                             capture_output=True, text=True)
        self.assertEqual((run.returncode, run.stderr), (0, ""))
        return run.stdout

    def test_hook_is_silent_when_all_is_well(self):
        self.assertEqual(self.run_hook(), "")

    def test_hook_reports_a_manifest_it_cannot_read(self):
        for text in ("atoms: [\n", ""):
            self.write(".agents/atoms.yaml", text)
            self.assertIn("could not run", json.loads(self.run_hook())["systemMessage"])


if __name__ == "__main__":
    unittest.main()
