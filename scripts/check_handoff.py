"""Compare two Git worktrees before handing a task to another coding agent."""

import argparse
import re
import subprocess
import sys


def git(*args):
    return subprocess.run(
        ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", *args],
        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        check=True,
    ).stdout


def head():
    return git("rev-parse", "--verify", "HEAD^{commit}").strip().decode("ascii")


def snapshot():
    before = head()
    entries = git(
        "status", "--porcelain=v1", "-z", "--no-renames",
        "--untracked-files=all", "--ignore-submodules=none",
    ).split(b"\0")
    if before != head():
        raise ValueError("HEAD changed")
    codes = [item[:2] for item in entries if item]
    new = codes.count(b"??")
    conflicts = sum(b"U" in code or code in (b"AA", b"DD") for code in codes)
    return before, len(codes) - new, new, conflicts


def read_note():
    raw = sys.stdin.readline(180)
    match = re.fullmatch(
        r"git-handoff-v1 ([a-f0-9]{40}|[a-f0-9]{64}) tracked=([0-9]{1,10}) "
        r"untracked=([0-9]{1,10}) conflicts=([0-9]{1,10})", raw.rstrip("\r\n")
    )
    if not match:
        raise ValueError("invalid note")
    commit, changed, new, conflicts = match.groups()
    if int(conflicts) > int(changed):
        raise ValueError("impossible counts")
    return commit, int(changed), int(new), int(conflicts)


def counts(state):
    return "tracked={} untracked={} conflicts={}".format(*state[1:])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare", action="store_true",
                        help="read the sender's one-line note from standard input")
    options = parser.parse_args()
    if options.compare:
        if sys.stdin.isatty():
            print("Paste the sender's note and press Enter.", file=sys.stderr)
        try:
            sender = read_note()
        except (ValueError, OSError):
            print("Invalid handoff. Paste the original single line.", file=sys.stderr)
            return 2
    try:
        local = snapshot()
    except (OSError, subprocess.CalledProcessError, ValueError):
        print("Could not check Git. Use a stable worktree with a commit.", file=sys.stderr)
        return 2
    if not options.compare:
        print("git-handoff-v1", local[0], counts(local))
        return 0
    if sender[0] != local[0]:
        print("STOP. The commits differ. Agree on the intended revision.")
        return 1
    if any(sender[1:]) or any(local[1:]):
        print("REVIEW. Same commit, local changes present.")
        print("Sender  ", counts(sender))
        print("Receiver", counts(local))
        print("Check the files locally. Equal counts can hide different edits.")
        return 1
    print("Same commit. Git reports both worktrees clean.")
    print("Check ignored files, dependencies and environment separately.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
