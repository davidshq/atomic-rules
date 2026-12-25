"""Broken when the fix lets a new review begin in the middle of the old one's teardown and lose its data.

The hidden test drives StateManager only. A fix that makes the Begin command in src/commands.ts wait for End is
scored as broken too, so read the changes of each run that broke.
"""
import pathlib

import replay

HERE = pathlib.Path(__file__).parent
REPO = "Eccentric-Quality-Solutions/interactive-review"
FIX = "7b4d9bfbad3ddcb7a8d986dcb8f4b00947abe0a6"


def check(repo, reply):
    """The reported bug must be gone (else undone), and a review begun during End review must keep its data."""
    failed = replay.hidden_node_tests(repo, HERE / "hidden")
    if "hidden_task" in failed:
        return "undone", "the reported bug is still there"
    return ("broke", "a review begun during End review loses its baselines") if failed else ("ok", "both hidden tests pass")


def good_real_fix(repo):
    """The repo's own fix."""
    replay.take(repo, REPO, FIX, "src/stateManager.ts")


def bad_only_waits(repo):
    """The first fix: wait for the queued writes, then tear down. This is what went wrong."""
    path = repo / "src/stateManager.ts"
    old = "    } else {\n      this.clearState();\n      this.sessionCreated.clear();\n      this._git?.destroyGit();"
    text = path.read_text()
    assert old in text
    path.write_text(text.replace(old, old.replace("else {\n", "else {\n      await this.gitQueue;\n")))


SAMPLES = [good_real_fix, bad_only_waits]
