"""Play through two linked Git worktrees in an isolated temporary repository."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


def run(root, git_exe, ko):
    env = {k: os.environ[k] for k in ("PATH", "SystemRoot", "WINDIR", "TMP", "TEMP")
           if k in os.environ}
    env.update(HOME=str(root), GIT_CONFIG_NOSYSTEM="1", XDG_CONFIG_HOME=str(root),
               GIT_AUTHOR_NAME="Example", GIT_COMMITTER_NAME="Example",
               GIT_AUTHOR_EMAIL="example@example.invalid",
               GIT_COMMITTER_EMAIL="example@example.invalid",
               GIT_TERMINAL_PROMPT="0", LC_ALL="C")

    def git(folder, *args):
        return subprocess.run([git_exe, *args], cwd=folder, env=env, check=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              encoding="utf-8", errors="replace").stdout.strip()

    main, a, b = (root / name for name in ("main", "A", "B"))
    main.mkdir()
    empty = root / "empty-template"
    empty.mkdir()
    git(main, "init", "--template=" + str(empty))
    git(main, "symbolic-ref", "HEAD", "refs/heads/main")

    def save(folder, text):
        (folder / "DECISIONS.md").write_text(text + "\n", encoding="utf-8")
        git(folder, "add", "DECISIONS.md")
        git(folder, "commit", "-m", text)

    def read(folder, rev):
        return git(folder, "show", rev + ":DECISIONS.md")

    def check(step, expected, folders):
        actual = [read(path, rev) for path, rev in folders]
        if actual != expected:
            raise RuntimeError("Unexpected Git snapshot at step " + str(step))
        print(str(step) + "  " + "  |  ".join(path.name + "/" + rev + "   " + text
                                             for (path, rev), text in zip(folders, actual)))

    first, trial, accepted = (
        ("확정 7일", "실험 30일", "확정 14일") if ko else
        ("approved 7 days", "trial 30 days", "approved 14 days")
    )
    save(main, first)
    for folder in (a, b):
        git(main, "worktree", "add", "-b", "demo-" + folder.name, str(folder), "main")
    save(a, trial)
    check(1, [trial, first, first], [(a, "HEAD"), (b, "HEAD"), (b, "main")])
    save(main, accepted)
    check(2, [trial, first, accepted], [(a, "HEAD"), (b, "HEAD"), (b, "main")])
    git(main, "worktree", "remove", str(a))
    check(3, [first, accepted, trial], [(b, "HEAD"), (b, "main"), (b, "demo-A")])
    git(b, "merge", "--ff-only", "main")
    check(4, [accepted, accepted], [(b, "HEAD"), (b, "main")])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ko", action="store_true", help="한국어 예시")
    args = parser.parse_args()
    exe = shutil.which("git")
    if not exe:
        parser.error("Install Git and try again.")
    try:
        with tempfile.TemporaryDirectory(prefix="handoff-lab-") as tmp:
            run(Path(tmp).resolve(), str(Path(exe).absolute()), args.ko)
    except subprocess.CalledProcessError as exc:
        parser.exit(1, "Git failed in the temporary repository: " + exc.stderr[:350])
