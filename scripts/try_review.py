"""Run a Git handoff exercise using two disposable worktrees, Python 3.8+ and Git."""
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory


def run(root):
    git_path = shutil.which("git")
    if not git_path:
        raise SystemExit("Install Git first.")
    env = {k: os.environ[k] for k in ("PATH", "SYSTEMROOT", "WINDIR") if k in os.environ}
    env.update(HOME=str(root), GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_TERMINAL_PROMPT="0", LC_ALL="C")

    def git(folder, *args):
        cmd = [os.path.abspath(git_path), "-c", "user.name=Demo",
               "-c", "user.email=demo@example.invalid", *args]
        return subprocess.run(cmd, cwd=folder, env=env, check=True, timeout=20,
                              stdout=subprocess.PIPE).stdout.decode("utf-8").strip()

    def write(folder, count):
        (folder / "settings.txt").write_bytes(f"retry_count={count}\n".encode("ascii"))

    sender, reviewer = root / "sender", root / "reviewer"
    sender.mkdir()
    git(sender, "init", "-q", "--template=")
    write(sender, 0)
    git(sender, "add", "settings.txt")
    git(sender, "commit", "-qm", "baseline")
    git(sender, "worktree", "add", "-q", "--detach", str(reviewer), "HEAD")

    for folder, count in ((sender, 1), (reviewer, 5)):
        write(folder, count)
        git(folder, "add", "settings.txt")
        write(folder, 2)

    same_patch = git(sender, "diff", "HEAD") == git(reviewer, "diff", "HEAD")
    print("Same git diff HEAD:", same_patch)
    staged_ids = [git(w, "rev-parse", ":settings.txt") for w in (sender, reviewer)]
    disk_ids = [git(w, "hash-object", "--", "settings.txt") for w in (sender, reviewer)]
    print("Same staged contents:", staged_ids[0] == staged_ids[1])
    print("Same working file contents:", disk_ids[0] == disk_ids[1])
    if len(set(staged_ids)) != 2 or len(set(disk_ids)) != 1 or set(staged_ids) & set(disk_ids):
        raise SystemExit("Unexpected staged or working file contents.")
    print("Worktree    Status    Staged    On disk    Committed")
    for folder in (sender, reviewer):
        status = git(folder, "status", "--short").split()[0]
        staged = git(folder, "show", ":settings.txt").partition("=")[2]
        current = (folder / "settings.txt").read_text(encoding="ascii").strip().partition("=")[2]
        git(folder, "commit", "-qm", "record staged change")
        recorded = git(folder, "show", "HEAD:settings.txt").partition("=")[2]
        if status != "MM" or recorded != staged or recorded == current or not same_patch:
            raise SystemExit("This Git setup produced a different result.")
        print(f"{folder.name:<12}{status:<10}{staged:<10}{current:<11}{recorded}")

    # With text normalization, a Git comparison and a byte-for-byte comparison can differ.
    (sender / ".gitattributes").write_bytes(b"note.txt text eol=crlf\n")
    (sender / "note.txt").write_bytes(b"check the signs\r\n")
    git(sender, "add", ".gitattributes", "note.txt")
    staged_id = git(sender, "rev-parse", ":note.txt")
    normalized = git(sender, "hash-object", "--", "note.txt")
    literal = git(sender, "hash-object", "--no-filters", "--", "note.txt")
    print("CRLF example, Git contents match:", staged_id == normalized)
    print("CRLF example, raw bytes match:", staged_id == literal)
    if staged_id != normalized or staged_id == literal:
        raise SystemExit("Unexpected line ending normalization.")

    # Same contents, different file mode. Comparing contents alone misses this one.
    scripts, modes = [], []
    for folder, flag in ((sender, "+x"), (reviewer, "-x")):
        script = folder / "run.sh"
        script.write_bytes(b"#!/bin/sh\necho ready\n")
        script.chmod(0o755)
        git(folder, "add", "--chmod=" + flag, "run.sh")
        mode, blob = git(folder, "ls-files", "--stage", "--", "run.sh").split()[:2]
        scripts.append(blob)
        modes.append(mode)
    print("Script example, same staged contents:", scripts[0] == scripts[1])
    print("Script example, staged modes:", *modes)
    if scripts[0] != scripts[1] or modes != ["100755", "100644"]:
        raise SystemExit("Unexpected staged file mode.")
    if os.name != "posix":
        return
    for folder in (sender, reviewer):
        out = root / (folder.name + "-staged")
        out.mkdir()
        git(folder, "checkout-index", "--prefix=" + str(out) + os.sep, "--", "run.sh")
        try:
            said = subprocess.run([str(out / "run.sh")], cwd=out, env=env, timeout=20,
                                  stdout=subprocess.PIPE).stdout.decode("utf-8").strip()
        except PermissionError:
            said = "Permission denied"
        print(f"{folder.name} staged copy, ./run.sh:", said)

if __name__ == "__main__":
    with TemporaryDirectory(prefix="review-demo-") as temp:
        run(Path(temp).resolve())
