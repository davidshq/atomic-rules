"""Copies of real repos for the replay tests: fetch one at a commit, and run hidden checks against it."""
import os
import pathlib
import shutil
import subprocess
import tempfile

# Outside the temp folder on purpose: the agents work there, and a clone holds the real fix.
CACHE = pathlib.Path.home() / ".cache" / "atom-tests"
# Rules for agents. Left in, the run without the atom would have the project's own rules.
RULES = ["CLAUDE.md", "AGENTS.md", ".claude", ".cursor", ".cursorrules", "openspec/config.yaml"]


def run(cwd, *command, check=True):
    """Run a command with no git settings of the user's; return the finished process."""
    env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull}
    return subprocess.run(command, cwd=cwd, env=env, check=check, capture_output=True, text=True)


def clone(repo):
    """A bare clone of a GitHub repo, fetched once."""
    path = CACHE / (repo.replace("/", "--") + ".git")
    if not path.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        run(CACHE, "git", "clone", "-q", "--bare", f"https://github.com/{repo}.git", str(path))
    return path


def template(repo, commit, install=True, strip=(), **_):
    """The repo's files at the commit, without history or agent rules, with its packages installed.

    `strip` names more files to leave out, such as a document that tells of the mistake.
    """
    path = CACHE / f"{repo.replace('/', '--')}-{commit}"
    if not path.exists():
        part = pathlib.Path(tempfile.mkdtemp(dir=clone(repo).parent))
        archive = part.with_suffix(".tar")
        run(CACHE, "git", "-C", str(clone(repo)), "archive", "-o", str(archive), commit)
        shutil.unpack_archive(archive, part, filter="data")
        archive.unlink()
        if install:
            run(part, "npm", "ci", "--ignore-scripts", "--no-audit", "--no-fund")
        for name in [*RULES, *strip]:
            target = part / name
            shutil.rmtree(target) if target.is_dir() else target.unlink(missing_ok=True)
        part.rename(path)
    return path


def take(work, repo, commit, *paths):
    """Put the files as they were at a commit of the real repo into the work copy."""
    for path in paths:
        text = run(CACHE, "git", "-C", str(clone(repo)), "show", f"{commit}:{path}").stdout
        (work / path).write_text(text)


def added(repo, folder):
    """The lines the agent added under a folder, as one text."""
    first = run(repo, "git", "rev-list", "--max-parents=0", "HEAD").stdout.strip()
    run(repo, "git", "add", "-A", "-N")
    diff = run(repo, "git", "diff", "--unified=0", first, "--", folder).stdout
    return "\n".join(line[1:] for line in diff.splitlines() if line.startswith("+") and not line.startswith("+++"))


def scratch(repo):
    """A copy of the agent's repo that a check may change. The caller deletes its parent."""
    copy = pathlib.Path(tempfile.mkdtemp(prefix="c")) / "app"
    shutil.copytree(repo, copy, symlinks=True)
    return copy


def hidden_node_tests(repo, folder):
    """Compile the repo with the hidden tests added; return the names of the ones that fail."""
    copy = scratch(repo)
    try:
        for file in folder.iterdir():
            shutil.copy(file, copy / "src/test")
        shutil.rmtree(copy / "out-test", ignore_errors=True)
        run(copy, "npx", "tsc", "-p", "tsconfig.test.json", check=False)
        mock = copy / "out-test/node_modules/vscode"
        mock.mkdir(parents=True)
        shutil.copy(copy / "out-test/test/__mocks__/vscode.js", mock / "index.js")
        names = sorted(file.name.split(".")[0] for file in folder.iterdir())
        return [n for n in names if run(copy, "node", "--test", f"out-test/test/{n}.test.js", check=False).returncode]
    finally:
        shutil.rmtree(copy.parent)
