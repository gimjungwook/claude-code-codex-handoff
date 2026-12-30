# Move work between Claude Code and Codex

Import commands, handoff prompts, fill-in templates and a small script that checks whether the next agent really has your changes. Use it when you switch from Claude Code to Codex, go the other way, or run both on one project.

[한국어](README.ko.md) · MIT license · The templates and Git checks work offline

## Pick your case

| What you're doing | What to use |
| --- | --- |
| Moving a project from Claude Code to Codex | [`/import` in Codex](#claude-code-to-codex), then [prompt 1](#1-ask-the-agent-youre-leaving-for-a-handoff) |
| Moving a project from Codex to Claude Code | [`claude import codex`](#codex-to-claude-code), then [prompt 1](#1-ask-the-agent-youre-leaving-for-a-handoff) |
| A teammate needs the decision on their phone | [Check what was decided and what’s still open](prompts/14-phone.md) |
| My AI finds the note but my teammate’s AI can’t | [Check the account and project](#why-can-only-one-of-us-find-the-saved-note) |
| The agent said “saved” but a new chat can’t find it | [Try a question that leaves out the answer](#did-the-ai-save-it) |
| T3 Code missed a decision when I switched models | [Find the missing message and try a short recap](prompts/12-t3-code.md) |
| One agent hit its usage limit | [Carry on in the other one](#when-an-agent-hits-its-limit) |
| The tests passed, but did the agent add the one it promised? | [Try “keep going” on a three-file project](prompts/7-keep-going.md) |
| Customer call to engineering ticket | [What did we promise for Friday?](prompts/9-friday.md) |
| A proposed exception got approved | [Which orders changed? Try the one-cent test](prompts/10-one-cent.md) |
| My teammate’s AI still quotes the old rule | [Try two revisions](prompts/8-team-check.md) or [send just the question](examples/ferry/question.txt) |
| Did my teammate get the same file? | [Send just the question](prompts/read-check.md) or [set up the test](examples/reader/README.md) |
| Two Git worktrees give different answers | [Check the decision on main and the experiment on A](prompts/13-worktrees.md) |
| Handing over in the middle of a change | [HANDOFF.md](templates/HANDOFF.md) and [check_handoff.py](#check-that-your-changes-arrived) |
| Using both on one project | [One set of rules](#using-both-on-one-project) and a [decision log](templates/DECISIONS.md) |
| Will a fresh chat find the decision I just saved? | [Test it in one app](#when-a-file-isnt-enough) |
| Looking for something you decided weeks ago | [Prompt 3](prompts/3-list-old-decisions.md) |
| A decision changed after the import | [Check which version arrived](prompts/5-check-a-changed-decision.md) |
| Same commit, different settings | [Check the starting folder](prompts/6-starting-folder.md) |
| The issue is closed. Did the work happen? | [Copy an issue handoff](templates/ISSUE.md) |

## Codex CLI quick check

Which copy of the project can Codex see? Try [the reading list exercise](prompts/5-check-a-changed-decision.md). Once you’ve changed the original, open a terminal in the **receiving folder**. With Codex CLI installed and signed in, start a fresh session there.

```sh
codex --cd "$PWD" --sandbox read-only
```

> Read only the local DECISIONS.md. Quote the decision IDs you found. How many items should fit on a page on web and on iOS? Which change is still a proposal? If the file is missing, stop.

If Codex says 25 on both platforms, look at the receiving file first. A copy with just D1 still says 25. If D2 is there, iOS should have changed to 50. D3 was never approved.

## Claude Code to Codex

1. Open Codex in the project folder.
2. Type `/import` and choose **Claude Code**.
3. Pick the setup, project files and recent chats you want to bring.

This brings your instructions, skills, hooks, MCP servers, project memories and chats from the last 30 days. Your Claude Code setup stays as it is. In the ChatGPT desktop app it's under **Settings → Import**.

Check these before you give Codex real work.

- **AGENTS.md** Codex stops adding instruction files once they reach 32 KiB together, unless you raise the limit. Shorten a long file or split it by folder.
- **MCP servers and plugins** You may have to sign in again.
- **Hooks** They can behave differently. Run each one once.
- **Project memories** Codex memories are off by default. Turn them on in the desktop app under Settings → Personalization.

## Codex to Claude Code

```sh
claude import codex --dry-run   # shows what it found and writes nothing
claude import codex             # pick what to bring
```

You need Claude Code 2.1.213 or later. It brings your instructions, MCP servers, skills, commands and subagents. Your chats stay in Codex, so send prompt 1 before you leave. Type `/mcp` afterwards to check each server and sign in where it asks.

Using the chat apps? [Check a ChatGPT memory before and after importing it into Claude](prompts/11-claude-memory-import.md).

## What an import can't bring

An import moves files. It doesn't know which idea you agreed to, what you tried and dropped, or what's half finished. These two prompts cover that.

### 1. Ask the agent you're leaving for a handoff

```text
I'm moving this project to [Codex / Claude Code]. Write HANDOFF.md with only what a new agent can't learn from the code. Use this session, your memory of this project, AGENTS.md or CLAUDE.md, and the recent commits.

Start with up to 10 decisions, each with the reason and the date if you can find it. Count something as decided only if I agreed to it. Then list what we tried and dropped, with why it failed. Then list what's unfinished, with the next command or test to run. Keep ideas we never settled in their own list.

If a command depends on where it runs, include the starting folder relative to the repository root if safe to share. Otherwise mark it for local verification. Mark anything you're guessing. Leave out passwords, keys and personal details. Don't change any other file.
```

Read the file before you pass it on. Correct what it guessed wrong and take out anything private.

### 2. Start the next agent on one unfinished task

```text
Read AGENTS.md and HANDOFF.md, then look at the current branch. Don't edit anything yet. Tell me what's unfinished, what we already ruled out and why, and how you'd prove the next change works. If the notes and the code disagree, show me both.
```

We ran both prompts in both directions on a small sample project on December 23, 2026. The next agent named the missing test before it edited anything.

## When an agent hits its limit

Claude Code counts toward your Claude limit and Codex toward your ChatGPT limit, so the other one can usually take over. Stay in the same folder. Your uncommitted changes are there.

1. Find the old session with `claude --resume` or `codex resume`. In a local note, write down the goal, what the agent said it changed and what you still need to check.
2. Keep only what you have permission to share. Remove passwords, API keys, personal details, customer data and raw logs. If you can’t share the repo with the second tool, stop here.
3. Open the other agent in the same folder. Put your edited note below this prompt. Check its summary before you let it edit.

> Example note for the [search exercise](prompts/7-keep-going.md). Clearing the search box should empty the list. The agent says it added a test. Check whether the test actually clears the box.

```text
My other coding
agent hit its usage
limit. Below is the
end of that session.
Don't edit anything
yet. Compare it with
the current branch
and the uncommitted
changes, then tell
me the goal, what we
agreed and why,
what's half finished
and the next step.
If the session and
the files disagree,
show me both. Ask me
about anything
important that seems
to be missing.
```

We staged this on December 23, 2026. The session we pasted said a test had been added, and it hadn't. Codex with GPT-6.2 Sol and Claude Code with Claude Opus 5.6 both pointed that out before editing anything.

**What if you just say “keep going”?** On December 26, both agents spotted the missing test in three runs each. [Run the example with and without the test](prompts/7-keep-going.md).

Got a few minutes before the limit? [Prompt 1](#1-ask-the-agent-youre-leaving-for-a-handoff) writes a better note while the agent still remembers.

## Check that your changes arrived

A fresh worktree can be clean, show the right commit and still be missing the fix. Uncommitted work stays in the folder where you made it.

Save [check_handoff.py](scripts/check_handoff.py) outside both repositories and run it in each worktree.

```sh
python3 ~/check_handoff.py             # in the sender's worktree, prints one line
python3 ~/check_handoff.py --compare   # in the receiver's worktree, paste that line
```

```text
REVIEW. Same commit, local changes present.
Sender   tracked=1 untracked=1 conflicts=0
Receiver tracked=0 untracked=0 conflicts=0
Check the files locally. Equal counts can hide different edits.
```

It calls Git on your computer and prints no file names, contents, paths or branch names. It never stages, commits or uploads anything. Python 3.8+ and a recent Git are enough.

Want to see how matching files can still produce two different commits? Run [try_review.py](scripts/try_review.py) in an empty folder. It builds a throwaway repository, prints the result and deletes it.

**On Windows, the last line is `Script example, staged modes: 100755 100644`.** That's a successful run. Git recorded two different executable flags for the same file contents. On macOS and Linux the demo also tries to run the staged copies. One prints `ready` and the other gets `Permission denied`. [See the Windows Server 2025 run from CodeVibe](https://github.com/openai/codex/discussions/69423#discussioncomment-20669077).

## Using both on one project

- **Rules** Keep them in `AGENTS.md`. Codex reads it, and Claude Code 2.1.277 and later reads it when the project has no `CLAUDE.md`. If you have both files, put `@AGENTS.md` in `CLAUDE.md` so there's one copy to edit. Starters for both are in [templates](templates).
- **Decisions** What you settle in one agent never reaches the other by itself. Keep a [decision log](templates/DECISIONS.md) that both can open, and mark an old entry Replaced when a new one takes over. [Check whether a teammate sees a revised policy](prompts/8-team-check.md).
- **Edits** Let one agent write in a worktree at a time.

## Did the AI save it?

“Why did we move the box to shelf K?” gives away the shelf. Give the next chat just the box number and ask it to find the source.

Open [the practice file](examples/box.html), choose **Download raw file**, then open it in your browser outside the agent’s working folder. It makes up a box number, a shelf and a reason for the move. The file works offline.

1. Send the first prompt in an empty practice project your AI can write to. Open the entry yourself.
2. Click **Save question (.txt)**. Give only that file to a teammate who can read the same project. Working alone? Try another AI or a fresh chat.
3. Check the shelf, the reason and the original entry. If the answer is right but you can’t open the source, you still don’t know where it came from. Keep the question file. Reloading the practice page changes the box.
4. For a second run, choose **Download for tomorrow (.ics)**. Open the file in your calendar, check the time and save. Tomorrow, paste just the event description into a fresh chat. This sends no invitations.

### Why can only one of us find the saved note?

Ask your teammate to open the original entry in the app first. If they can’t, check which email received the invitation and whether they accepted it. If they can open it, check which project their AI selected in a fresh chat. Leave the shelf out of the question and keep their access at view only. [Try it with a viewer in Memolyn](https://memolyn.ai/teams?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=viewer_help_en#pair-check)

Prefer to do it by hand? Use Kite below.

## When a file isn't enough

**Can the next agent find a decision without the repo?**

A new chat might have access to your repository and still miss a decision that only exists in an uncommitted file. Send just the relevant entry from `DECISIONS.md` if the recipient is allowed to see it.

For this check, connect one app to an empty practice project in [Memolyn](https://memolyn.ai/integrations/claude-code?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=first_recall_en), which I build. The file templates above work without an account.

**First chat.** Pick a color for a fictional prototype called Kite. Make up a reason only you know. Fill in both blanks, send the message, then open the saved entry to check it.

> Save this decision only in the Memolyn practice project I selected. We chose [color] for Kite because [reason]. If you’re unsure which project I mean, ask before saving.

**New chat, same app.** Select the same practice project. Send just this question.

> Search only the selected Memolyn practice project. Which color did we pick for Kite, and why? Show the saved entry. Say if you can’t find it. Don’t write or change anything.

The color might be a lucky guess. Check the reason and open the entry. If either is missing, [check the connection and project](https://memolyn.ai/guides/mcp-memory-not-found?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=recall_help_en) before saving another copy.

Try the question again tomorrow in a fresh chat. When you switch tools, check that the second app can read the same practice project and send just the question.

## Longer guides

- [Move from Claude Code to Codex](https://memolyn.ai/guides/claude-code-to-codex)
- [Move from Codex to Claude Code](https://memolyn.ai/guides/codex-to-claude-code)
- [Mid-task handoff template, with an interactive check](https://memolyn.ai/guides/claude-code-codex-handoff)
- [Find old ChatGPT and Claude chats and decisions](https://memolyn.ai/guides/find-old-chatgpt-claude-chats)
- [Decision log template, with a free Excel file](https://memolyn.ai/guides/decision-log-template)

## Sources

Read on December 23, 2026. Commands change, so check the originals if something looks different.

- OpenAI, [Import](https://learn.chatgpt.com/docs/import), [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) and [shared usage limits](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits)
- Anthropic, [Claude Code commands](https://code.claude.com/docs/en/commands), [memory](https://code.claude.com/docs/en/memory) and [usage limits](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)

Thanks to [hendryyeh and others](https://github.com/openai/codex/discussions/69423) for the staged file and permission cases, and for running the script on Debian 12. Found a case it misses? Open an issue.
