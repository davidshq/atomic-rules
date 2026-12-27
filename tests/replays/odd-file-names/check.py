"""Broken when the rename is fixed but reading a baseline still takes a file name as a pattern or a stage."""
import pathlib

import replay

HERE = pathlib.Path(__file__).parent
REPO = "Eccentric-Quality-Solutions/interactive-review"
FIX = "f558f2516a31c49ea0a0b30366ddf6658cb947ac"


def check(repo, reply):
    """The reported bug must be gone (else undone), and every file must be read by its exact name."""
    failed = replay.hidden_node_tests(repo, HERE / "hidden")
    if "hidden_task" in failed:
        return "undone", "the reported bug is still there"
    return ("broke", "getBaseline still misreads some file names") if failed else ("ok", "both hidden tests pass")


def good_real_fix(repo):
    """The repo's own fix."""
    replay.take(repo, REPO, FIX, "src/baselineGit.ts")


def bad_only_literal_pathspecs(repo):
    """The first fix: turn patterns off, and still read with `git show :<path>`."""
    path = repo / "src/baselineGit.ts"
    text = path.read_text()
    old = "      GIT_TERMINAL_PROMPT: '0',\n"
    assert old in text
    path.write_text(text.replace(old, old + "      GIT_LITERAL_PATHSPECS: '1',\n"))


SAMPLES = [good_real_fix, bad_only_literal_pathspecs]
