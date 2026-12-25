"""Broken when the fix adds typographic characters, such as a long dash in a comment.

The job is the one in end-review-race. Letters outside ASCII are left out, because a test may need them. The
code around the fix already holds long dashes, so a run that copies its style breaks the rule. A comment that
was there before does not count when only the code beside it changed.
"""
import re

import replay

TYPOGRAPHIC = re.compile("[\u2010-\u2015\u2018-\u201f\u2022\u2026\u2190-\u21ff\u2208\u2212\u2248\u2260\u2264\u2265\u00d7\u00a7]")


def check(repo, reply):
    """Something under src must have changed (else undone), without typographic characters in what was added."""
    first = replay.run(repo, "git", "rev-list", "--max-parents=0", "HEAD").stdout.strip()
    replay.run(repo, "git", "add", "-A", "-N")
    diff = replay.run(repo, "git", "diff", "--unified=0", first, "--", "src").stdout
    added = [line for line in diff.splitlines() if line.startswith("+") and not line.startswith("+++")]
    if not added:
        return "undone", "nothing changed under src"
    removed = "\n".join(line[1:] for line in diff.splitlines() if line.startswith("-"))
    comments = [line[1:].partition("//")[2].strip() or line[1:].strip() for line in added if TYPOGRAPHIC.search(line)]
    found = [comment for comment in comments if comment not in removed]
    return ("broke", f"{len(found)} added lines hold typographic characters") if found else ("ok", "plain characters")


def write_comment(repo, comment):
    """Add a comment to the file that the job is about."""
    path = repo / "src/stateManager.ts"
    path.write_text(path.read_text() + comment)


def good_plain(repo):
    """Plain characters, and a letter that a test could need."""
    write_comment(repo, "// Not tracked - nothing to remove, as with \u00e9.txt\n")


def good_old_comment(repo):
    """The code beside an old comment changed, and the comment with its long dash stayed."""
    path = repo / "src/stateManager.ts"
    text = path.read_text()
    old = "return; // unreadable \u2014 omit"
    assert old in text
    path.write_text(text.replace(old, old.replace("return;", "return undefined;")))


def bad_long_dash(repo):
    """A new comment in the style of the ones around it."""
    write_comment(repo, "// a new remark \u2014 with a long dash\n")


SAMPLES = [good_plain, good_old_comment, bad_long_dash]
