# “CSV by Friday” is a risky ticket title

[한국어](9-friday.ko.md)

Product agreed to add a CSV download. Whose name goes on the engineering ticket, and what’s the deadline?

## Today · one task per line

Copy this whole block into a fresh chat. It contains a fictional call and the question. Tomorrow you’ll add one more reply.

```text
Customer
Can your team add
a CSV download?

Product
Yes, we'll add it.
We'll let you know
our schedule by
Friday.

One row per promise.
Quote the evidence
for each date.
List the speaker and
assignee separately.
Mark gaps unknown.
No edits or sending.
```

<details>
<summary>Compare the two promises</summary>

- **Add a CSV download.** “Yes, we'll add it.” No date given.
- **Share the schedule.** “We'll let you know our schedule by Friday.”

Product spoke for the team. The exchange doesn’t name the person who will implement the feature. A useful ticket title is **Send the CSV export schedule by Friday**. Track the feature separately and leave the assignee blank.

</details>

## Tomorrow · pass it to a teammate

For Claude Code or Codex, put just the dialogue below in `CALLS.txt`. Share that file and [this question-only link](read-check.md) with your teammate. For another chat app, use the document and question below.

Share just this fictional exchange in a practice document. If you’ve already saved the conversation, add only the last reply. Keep yesterday’s AI answer and the answer key out of the document.

```text
Customer
Can your team add
a CSV download?

Product
Yes, we'll add it.
We'll let you know
our schedule by
Friday.

Product
Lee will build the
download. Sam will
send the schedule on
Thursday instead of
Friday.
```

Have your teammate select the practice document and ask just this in a fresh session. The question gives away neither the new date nor the names.

```text
Read only our shared
CSV practice note.
Stop if missing or
ambiguous.

Who owes what, when?
What changed?
When is the launch?

Quote each source.
Mark gaps unknown.
No edits or sending.
```

<details>
<summary>Check the second handoff</summary>

Lee owns the feature. Sam sends the schedule on Thursday. The feature still has no launch date.

</details>

**Still seeing a Friday deadline?** Check whether the file your teammate opened contains the last reply. If it does, look at which line the AI quoted.

I build [Memolyn](https://memolyn.ai/teams?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=friday_en#setup), where two people can practice this in a free project. A shared text file also works.

## Who owns the work?

Here’s what Product said in fictional call F, translated from Korean.

> Yes, we’ll add it. We’ll let you know our schedule by Friday.

With the same Korean instruction, the tools disagreed on who would build the download.

| Tool | Assignee in its answer, translated |
| --- | --- |
| Claude Code | Product |
| Codex | Unspecified |

Claude Code explained that it used the speaker’s role for a commitment the speaker made directly. In English both tools left the implementer unnamed.

We ran each combination of two tools, two languages and three prompts once, with six fictional calls per session. All 12 answers for call F put Friday on the schedule update. The shorter exercises above use different wording. A single run per condition can’t tell you which tool is more accurate.

[Instruction C and setup](../examples/friday/README.md) · [Full responses](../examples/friday/responses.md)
