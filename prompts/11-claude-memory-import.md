# Did Claude import the right ChatGPT memory?

[한국어](11-claude-memory-import.ko.md) · [Moving a Codex setup into Claude Code?](../README.md#codex-to-claude-code)

The import button in Claude’s web and desktop apps is under **Settings → Your Claude → Import**. You can paste the facts you checked in ChatGPT, choose **Add to memory** and review the entry in Claude’s memory panel. Try the question below before you import anything.

An entry can look perfect. Can you get the answer back without pasting the note a second time?

## Try a fictional handoff

You're packing a laptop for a demo. On paper, invent a project name, a build number and a reason to use that build. Leave the reviewer undecided.

**Before importing**, replace PROJECT below. Send just this question in a new Claude chat. Keep the note, this page and your files out of the chat.

```text
For PROJECT,
which build goes on
the demo laptop?
Why that build?
Who will review it?

If you don't know,
say so. No edits.
```

If the answer already matches your note, try a different project and build. Otherwise, keep the reply for comparison.

**Import one sentence** with the three blanks filled in. Use an account where you can save practice data.

```text
For PROJECT,
use build NUMBER
on the demo laptop
because REASON.
```

**When the entry appears**, ask the original question in a regular new chat with Memory on. [Incognito chats](https://support.claude.com/en/articles/12260368-use-incognito-chats) and chats with Memory off skip what Claude already remembers.

| Check | What to look for |
| --- | --- |
| Memory panel | The build number and the reason are both there. |
| Fresh reply | It gives both without a hint. |
| Reviewer | It leaves the name open. |

A missing entry and a missed answer are different problems. If the entry is right, pasting it into the chat would hide a recall failure. If the entry is missing, check the account and [Anthropic’s import notes](https://support.claude.com/en/articles/12123587-import-and-export-your-memory-from-claude). Import is experimental and the menu varies by version.

Tomorrow, change the build on paper. Ask again. Claude still has the old number, which is all you’ve told it. Now edit the entry in Claude and try one more fresh chat. Does it give the new build?

For a real handoff, agree on one place to record changes so your teammate knows which copy to trust. Remove the practice entry when you finish.

I build Memolyn. For real work, here’s a [free checklist for choosing what to copy from ChatGPT](https://memolyn.ai/guides/chatgpt-to-claude-memory?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=import_test_en#choose). Keep your full export private.
