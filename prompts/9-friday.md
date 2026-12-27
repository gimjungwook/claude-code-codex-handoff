# “CSV by Friday” is a risky ticket title

[한국어](9-friday.ko.md)

Product agreed to add a CSV download. Whose name goes on the engineering ticket, and what’s the deadline?

## Today · one task per line

Copy this whole block into a fresh chat. It contains a fictional call and the question. If you’re using a practice file, save only the first two lines.

```text
Customer: Can your team add a CSV download?
Product: Yes, we'll add it. We'll let you know our schedule by Friday.

Turn this exchange into a handoff. Give each promise its own row.
Quote the words that set its date. Separate the speaker from the person assigned to do it.
If a date or owner is missing, say so. Don't edit files or send messages.
```

<details>
<summary>Compare the two promises</summary>

| What the team agreed to do | When | Evidence |
| --- | --- | --- |
| Add a CSV download | No date given | “Yes, we'll add it.” |
| Tell the customer the schedule | By Friday | “We'll let you know our schedule by Friday.” |

Product spoke for the team. The exchange doesn’t name the person who will implement the feature. A useful ticket title is **Send the CSV export schedule by Friday**. Track the feature separately and leave the assignee blank.

</details>

## Tomorrow · pass it to a teammate

Put just these three lines in a shared practice document. If you saved the original exchange, add only the last line. Keep yesterday’s AI answer and the answer key out of the document.

```text
Customer: Can your team add a CSV download?
Product: Yes, we'll add it. We'll let you know our schedule by Friday.
Product: Lee will build the download. Sam will send the schedule on Thursday instead of Friday.
```

Have your teammate select the practice document and ask just this in a fresh session. The question gives away neither the new date nor the names.

```text
Read only our shared CSV practice document. If you find none or more than one, stop and tell me.
Who owns each task now, and when is it due? What changed? When will the feature ship?
Quote your evidence. Leave missing details open. Don't edit files or send messages.
```

<details>
<summary>Check the second handoff</summary>

Lee owns the feature. Sam sends the schedule on Thursday. The feature still has no launch date. If the answer still puts the reply on Friday, check whether your teammate received the third line.

</details>

**Did you have to resend the update?** If the third line is missing, check whether your teammate can open the latest copy. If it’s there but the deadline is wrong, compare the answer with the line the AI quoted.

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
