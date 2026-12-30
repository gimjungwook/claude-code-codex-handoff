# Do Git worktrees share project memory in Codex or Claude Code?

[한국어](13-worktrees.ko.md)

Ask two agents how long a download link lasts. One says 30 days. The other says 7. Your team agreed on 14 yesterday. Both agents can point to a file.

Linked Git worktrees share local branches and commits. Each folder has its own checked-out files. Git doesn't sync your AI conversations. Here’s how to tell whether the agent read an old decision or an experiment.

## Try it in one minute

Run this from the root of this guide with Python 3 and Git, or [download the script](../scripts/try_worktrees.py) and run it from the folder you saved it in. It makes and removes a temporary repository. It runs offline and makes no model calls.

```sh
python3 scripts/try_worktrees.py
```

If you saved only the file, run `python3 try_worktrees.py`.

| What just happened | What you can read from B |
| --- | --- |
| A commits a 30-day trial on its branch | B still has the 7-day rule. |
| The team approves 14 days on local main | B’s file says 7. B can already read 14 on main. |
| A’s worktree is removed | The trial is still readable on branch demo-A. The approved rule stays on main. |
| B catches up to main | B’s file now says 14. The trial never became policy. |

## Ask before the next edit

Say the same thing in each session. Replace the branch and file if your team records decisions elsewhere.

> Read DECISIONS.md here and on local main. Which expiry period has the team approved? Quote the line and name the branch. If the two copies differ, show both and stop before editing. If you can’t find the decision, say what’s missing.

In B, compare these two snapshots yourself. Both commands only read commits. Local main may be behind the remote.

```sh
git show HEAD:DECISIONS.md
git show refs/heads/main:DECISIONS.md
```

One detail matters if you work with a client. A teammate with this repository can still read the trial commit after you remove A’s folder. Keep confidential experiments in a separate repository with the right access controls.

## When your teammate works outside Git

Give them just the approved rule. Tomorrow, have them open a fresh chat and ask when the link expires and where that number came from. A date with the wrong source is worth investigating.

I build [Memolyn](https://memolyn.ai/teams?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=worktrees_en#pair-check). If you want to try the same check there, use two free accounts and share a practice project with view access. [Here’s how to set it up](8-team-check.md). Leave the experiment out.
