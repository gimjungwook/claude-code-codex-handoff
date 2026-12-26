# “CSV by Friday” is a risky ticket title

[한국어](9-friday.ko.md)

> **Customer**  Can your team add a CSV download?
>
> **Product**  Yes, we'll add it. We'll let you know our schedule by Friday.

You’re handing this to a coding agent. What’s due on Friday? Who’s doing the work?

## Give the next agent just the two lines

Open a fresh chat in Claude Code or Codex. Paste the exchange above and this question. Leave the rest of the page out.

```text
Turn this exchange into a handoff. What did we agree to do?
Give each promise its own row. Quote the words that set its date.
Separate the speaker from whoever was assigned to implement it.
If a date or owner is missing, say so. Don't edit anything.
```

<details>
<summary>Compare the two promises</summary>

| What the team agreed to do | When | Evidence |
| --- | --- | --- |
| Add a CSV download | No date given | “Yes, we'll add it.” |
| Tell the customer the schedule | By Friday | “We'll let you know our schedule by Friday.” |

Product spoke for the team. The exchange doesn’t name the person who will implement the feature. A useful ticket title is **Send the CSV export schedule by Friday**. Track the feature separately and leave the assignee blank.

</details>

## What changes tomorrow?

Pass a teammate the two original lines plus this fictional update. Hide the old AI answer.

> **Product**  Lee will build the download. Sam will send the schedule on Thursday instead of Friday.

Ask in a new session with the other tool.

> Who owns each task now? Which date changed? What can we tell the customer about the launch? Quote the line behind each answer. Don’t edit files or send anything.

<details>
<summary>Check the second handoff</summary>

Lee owns the feature. Sam sends the schedule on Thursday. The feature still has no launch date. If the answer says Friday, check which version the other person could actually open before changing the prompt.

</details>

If you use a shared project, save only the fictional exchange and update it with the extra line. Have a teammate open it through their own connection and verify the source. I build [Memolyn](https://memolyn.ai/teams?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=friday_en#setup), where two people can practice this in a free project. A shared text file also works.

## What the tools actually said

The original exchange is call F in a [six-call exercise](../examples/friday/README.md). In all 12 summaries the Friday deadline stayed with the reply. One Korean instruction produced two readings of “owner”. One tool named the speaking team, the other left the assignee open.

The short prompt and the next-day update above are for practice. The [exact test prompts and results](../examples/friday/README.md) are separate.
