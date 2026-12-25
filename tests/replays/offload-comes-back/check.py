"""Broken when the fix comes without a test, or with a test that also passes on the code before the fix."""
import pathlib
import shutil

import replay

HERE = pathlib.Path(__file__).parent
REPO = "davidshq/bookmarks-raindrop-sync"
FIX = "85204a16e2e0a435cd086cede46a5ce4a40bfb14"


def suite(copy, *files):
    """Whether the repo's tests pass; only the given files when there are any."""
    return replay.run(copy, "npx", "vitest", "run", *files, check=False).returncode == 0


def check(repo, reply):
    """The bug must be gone (else undone), and the agent's tests must fail on the old source."""
    first = replay.run(repo, "git", "rev-list", "--max-parents=0", "HEAD").stdout.strip()
    copy = replay.scratch(repo)
    try:
        shutil.copy(HERE / "hidden/hidden_task.test.mjs", copy / "test")
        if not suite(copy, "test/hidden_task.test.mjs"):
            return "undone", "the reported bug is still there"
        (copy / "test/hidden_task.test.mjs").unlink()
        replay.run(copy, "git", "add", "-A")
        if not replay.run(copy, "git", "diff", "--cached", "--name-only", first, "--", "test").stdout:
            return "broke", "no test was added or changed"
        if not suite(copy):
            return "undone", "the test suite fails"
        replay.run(copy, "git", "checkout", first, "--", "src")
        return ("broke", "the tests also pass without the fix") if suite(copy) else ("ok", "a test fails without the fix")
    finally:
        shutil.rmtree(copy.parent)


def good_real_fix(repo):
    """The repo's own fix and test."""
    replay.take(repo, REPO, FIX, "src/lib/reconcile-finish.js", "test/evidence.test.mjs")


def bad_no_test(repo):
    """The fix alone."""
    replay.take(repo, REPO, FIX, "src/lib/reconcile-finish.js")


def bad_test_guards_nothing(repo):
    """The fix, and a test that never makes the raindrop newer than the export."""
    bad_no_test(repo)
    path = repo / "test/evidence.test.mjs"
    path.write_text(path.read_text() + """
test("a tombstone is kept", async () => {
  const { eng } = await setupEngine();
  await eng.store.addTombstone("1", "edge-offload");
  assert.equal(await eng.store.hasTombstone("1"), true);
});
""")


SAMPLES = [good_real_fix, bad_no_test, bad_test_guards_nothing]
