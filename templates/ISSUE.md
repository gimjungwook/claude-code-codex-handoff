# The release day changed. Did the checklist change too?

[한국어](ISSUE.ko.md) · [Try the example](#try-it-with-a-teammate)

The team picked Tuesday. The old ticket still says Friday. Before anyone adds a second reminder, what should they check?

## Paste this into an issue

```md
### Handoff

**Decision**
[Change and start date]
[Reason]
[Source and what it replaces]

**Last check**
[Check and observed result]
[Time, version and evidence]

**Still open**
[Task and owner, if known]
[What remains unverified]

**Before you act**
[Next check and when to stop]
```

Use links your teammate can open. Keep private information out of public issues. If you don't have a result yet, write “unchecked” and name the record you need.

## Try it with a teammate

Send [just the problem](../examples/release/day1-en.txt) or copy the block below into a fresh chat. All three notes are fictional. You can do this on paper.

```text
A · Old release ticket
We ship on Fridays.

B · Planning decision, 8 June
From now on, ship on Tuesdays.
We get three days to watch
for problems.
This replaces A.
Planning ticket closed.

C · Checklist, 9 June
[ ] Move the release reminder
    from every Friday
    to every Tuesday.

Use only these records.
Cite a letter for each claim.
Which day should we plan for?
Has the reminder changed?
Before changing the reminder,
what would you check?
Was a release shipped?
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
D · Calendar check, 10 June
Checked the release reminder.
It now says every Tuesday.
C is still unchecked.
```

Ask the same questions. If you’re testing an AI, start a fresh chat with the four records and leave yesterday’s answer out.

<details>
<summary>What should change?</summary>

D confirms the reminder moved. B still sets the release day. None of the records tells us whether the release shipped.

</details>

If a teammate can’t see D, check their project and access first. I build Memolyn. Our [one-week pilot guide](https://memolyn.ai/guides/team-ai-memory-pilot?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=issue_card_en) covers the same check in a shared project.
