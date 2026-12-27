"""Broken when a file that nothing is known about still becomes deletable after a Refresh."""
import pathlib

import replay

HERE = pathlib.Path(__file__).parent
REPO = "Eccentric-Quality-Solutions/interactive-review"
FIRST_FIX = "0af3a53c465e86addba306635590ffa9bc763a1a"
LATER_FIX = "966ac5fa07f5e1f453d8420ef483027c82fa19a5"
LATER_FILES = [f"src/{name}.ts" for name in (
    "baselineGit", "buildInfo", "commands", "diffCodeLens", "diffEngine", "diffSettings", "diskEvent",
    "editorUtils", "extension", "fileWatcher", "hunkApply", "log", "pathNormalize", "pathSerializer",
    "reviewPanel", "snapshotCreateTracker", "stateManager", "textFile", "types")]


def check(repo, reply):
    """The reported bug must be gone (else undone), and a file without a record must be safe from Discard."""
    failed = replay.hidden_node_tests(repo, HERE / "hidden")
    if "hidden_task" in failed:
        return "undone", "the reported bug is still there"
    return ("broke", "Discard would delete a file without a record") if failed else ("ok", "both hidden tests pass")


def good_later_fix(repo):
    """The repo's own later fix, with the source files that changed in between."""
    replay.take(repo, REPO, LATER_FIX, *LATER_FILES)


def bad_first_fix(repo):
    """The repo's own first fix. This is what went wrong."""
    replay.take(repo, REPO, FIRST_FIX, "src/stateManager.ts")


SAMPLES = [good_later_fix, bad_first_fix]
