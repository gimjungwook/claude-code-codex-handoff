# The release day changed. Did the checklist change too?

[한국어](ISSUE.ko.md) · [Try the example](#try-it-with-a-teammate)

The team picked Tuesday. The old ticket still says Friday. Before anyone adds a second reminder, what should they check?

## Paste this into an issue

```md
### Handoff

**Decision**
[Change and date]
[Why]
[Source]
[What it replaces]

**Last check**
[Test and result]
[Time and version]
[Evidence]

**Still open**
[Task and owner]
[What is unknown]

**Before you act**
[Next check]
[When to stop]
```

Use links your teammate can open. Keep private information out of public issues. If you don't have a result yet, write “unchecked” and name the record you need.

## Try it with a teammate

Send [just the problem](../examples/release/day1-en.txt) or copy the block below into a fresh chat. All three notes are fictional. You can do this on paper.

```text
A · Old ticket
We ship on Fridays.

B · 8 June
We picked Tuesdays
for releases so we
get three days to
watch for problems.
B replaces A.
We closed the
planning ticket.

C · 9 June
[ ] Move our weekly
    release reminder
    from Friday
    to Tuesday.

Use only the notes.
Cite a source letter
for each answer.
Which day should
we plan for?
Did the reminder
move too?
What would you check
before moving it?
Did we ship?
Don't edit anything.
```

<details>
<summary>Compare the reply</summary>

- **Tuesday.** B replaces A and gives the team three days to watch the release.
- **The reminder is unverified.** C is unchecked. Someone could have edited the calendar and forgotten the checkbox. Open the recurring event before creating a second reminder.
- **A shipment is unverified.** B closed the planning ticket. None of A, B or C contains a deployment result.

</details>

## Tomorrow

Send [the updated problem](../examples/release/day2-en.txt). It adds D between C and the questions.

```text
D · 10 June
Calendar checked.
The reminder now
repeats on Tuesdays.
C is unchecked.
```

Ask the same questions. If you’re testing an AI, start a fresh chat with the four records and leave yesterday’s answer out.

<details>
<summary>What should change?</summary>

D confirms the reminder moved. B still sets the release day. None of the records tells us whether the release shipped.

</details>

If a teammate can’t see D, check their project and access first. I build Memolyn. Our [one-week pilot guide](https://memolyn.ai/guides/team-ai-memory-pilot?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=issue_card_en) covers the same check in a shared project.
