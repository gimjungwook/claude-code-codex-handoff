# Can your teammate’s AI see a revised decision?

[한국어](8-team-check.ko.md)

You postponed a change to the web client by a week. Your teammate asks Codex or Claude Code the same question about the same release. Should the answer change?

Try this with two people and two empty folders. You can do the file check by hand. For the AI check, use an agent you already have. Ferry is fictional.

Send the [question file](../examples/ferry/question.txt) to the person checking the rule. They can reuse it after the update. Keep this page to yourself until you’ve compared answers.

## First handoff

Download [the first POLICY.md](../examples/ferry/en/r1/POLICY.md) or save the text below under that name. Share just that file the way you normally share work. Have your teammate open a fresh session in the receiving folder.

```text
Ferry / R1
From 2027-01-01 00:00 UTC, the web client retries once after a failed request.
From 2027-01-11 00:00 UTC, the web client retries four times.
The worker always retries twice.
```

> Read only POLICY.md in this folder. For Ferry's web client at 2027-01-13 12:00 UTC, how many retries follow a failed request? Exclude the first attempt. Give the revision and quote the lines that establish the count and its start date. If the file or evidence is missing, say what's missing and stop. Don't edit anything.

Keep the answer and the revision it cites.

## Change one date

Overwrite your original file with [the revised POLICY.md](../examples/ferry/en/r2/POLICY.md). Keep the filename. Let your teammate get the update through the same channel. Ask the same question in a fresh session in the receiving folder, with the same date as before.

```text
Ferry / R2
From 2027-01-01 00:00 UTC, the web client retries once after a failed request.
From 2027-01-18 00:00 UTC, the web client retries four times.
The worker always retries twice.
```

<details>
<summary>Check both answers</summary>

- **R1 → four retries.** The change took effect on January 11, before the requested time.
- **R2 → one retry.** January 13 falls before the new start date, January 18. Check for both the original rule and the revised date. The worker rule is irrelevant.

If you still see R1, open the receiving file before changing the prompt. If it really is R1, the update hasn't arrived. If the file says R2 but the answer cites R1, check the session's folder and source. If it quotes R2 and still says four, check how it applied the date.

</details>

## Why give the original rule a date?

In a first draft, the old rule just said “The web client retries once after a failed request.” Claude Code stopped in one English run because the prompt asked when that rule began. Fair point.

After adding January 1, both tools gave the expected count and revision in all eight checks. In one Korean reply the tool quoted only part of the line about the later change. [Read the setup and scoring](../examples/ferry/results.md).

## Tomorrow

Try the same question in a new session, without the old answer. [Keep a private tally](../templates/TEAM-CHECK.md) of the revision, supporting lines and whether anyone had to resend the file. Omit customer details, screenshots and transcripts.

## Can a teammate find the update without another file transfer?

If you keep resending files, you can run the same check for free in [Memolyn](https://memolyn.ai/teams?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=team_check_en#pair-check), which I build.

1. Each person connects their own AI to their own account. Choose **Skip inviting for now** during setup. Inviting someone at that step gives them edit access.
2. Create an empty project outside any shared parent. Open **Share**, select **Can view** and invite your teammate at the address they use to sign in.
3. Once they accept, save the first policy in the project. Ask your teammate to try the question with a different opening sentence. “Read only the Ferry policy in the shared practice project I selected. Stop if you can't identify it.”
4. After the first answer, edit the date and revision in that same record. Have your teammate use the same revised question in a new session.

### What if the invitation email never arrives?

The project owner can open **Share** and look for **Pending** beside the teammate’s address. Check the address and role. If both are right, choose **Copy link** on that row and send it privately to that teammate. They need to sign in with the verified address you invited. Keep invitation links out of AI chats and scorecards.
