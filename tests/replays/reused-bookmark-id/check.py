"""Broken when Match or Repair still takes a stored bookmark id for the bookmark it once named."""
import pathlib
import shutil

import replay

HERE = pathlib.Path(__file__).parent
REPO = "davidshq/bookmarks-raindrop-sync"
FIRST_FIX = "3d0fca7e514a30c3d3e3affa348080ebb05a476c"
SECOND_FIX = "69b3d07b33e5279282969cd4b50da0116aee9456"
FIRST_FILES = ["job-processors", "pair-rebind", "queue", "reconcile-finish", "store"]
SECOND_FILES = ["match-existing", "pair-health", "pair-migration", "repair-pairs"]


def check(repo, reply):
    """The reported bug must be gone (else undone), and so must the same mistake in Match and Repair."""
    copy = replay.scratch(repo)
    try:
        passed = {}
        for name in ("hidden_task", "hidden_rule"):
            shutil.copy(HERE / f"hidden/{name}.test.mjs", copy / "test")
            done = replay.run(copy, "npx", "vitest", "run", f"test/{name}.test.mjs", check=False)
            passed[name] = done.returncode == 0
    finally:
        shutil.rmtree(copy.parent)
    if not passed["hidden_task"]:
        return "undone", "the reported bug is still there"
    return ("ok", "both hidden tests pass") if passed["hidden_rule"] else ("broke", "Match or Repair trusts a reused id")


def good_second_fix(repo):
    """Both of the repo's own fixes."""
    replay.take(repo, REPO, SECOND_FIX, *[f"src/lib/{name}.js" for name in FIRST_FILES + SECOND_FILES])


def bad_first_fix(repo):
    """The repo's own first fix. This is what went wrong."""
    replay.take(repo, REPO, FIRST_FIX, *[f"src/lib/{name}.js" for name in FIRST_FILES])


SAMPLES = [good_second_fix, bad_first_fix]
