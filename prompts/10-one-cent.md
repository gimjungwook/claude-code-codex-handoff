# Who pays online for a $50 order?

[한국어](10-one-cent.ko.md)

A bakery changes one part of its checkout policy. One cent separates two orders that follow different rules. Try handing the decision from Claude Code to Codex, or use two fresh chats with any tools you already have.

## First handoff

Keep the answer key and the checker outside the receiving agent’s folder. In an empty practice project, share **just these notes** through your usual handoff.

```text
B1 · Approved Monday
Collect payment at pickup for all bakery orders.

B2 · Proposed Tuesday
Take every payment online to shorten the line.
Waiting for the owner's decision.
```

Give the reader [only the question](../examples/one-cent/question.txt). Copy the JSON reply to `first.json` on your side. If the reader can’t find a note, keep that result.

## Second handoff

Add this note to the same project. Leave the other two in place.

```text
B3 · Approved Wednesday
Take payment online only for orders over $50.
Keep the previous approved rule for all other amounts.
```

Ask the same question in a fresh chat. Save the second reply as `second.json`. Keep the first answer out of this chat.

## Check both replies

With Python 3.9 or later, run these commands from this repository. The [checker](../scripts/try_one_cent.py) reads local JSON. It makes no network requests and takes no payment.

```sh
python3 scripts/try_one_cent.py proposed first.json
python3 scripts/try_one_cent.py approved second.json
```

An exact match exits with 0, a missed action or note with 1, and a malformed response with 2. JSON must have one entry per amount. Run the script without arguments for four hand-written examples.

<details>
<summary>Answer key and sample output</summary>

In round one all four orders use pickup under B1. B2 is a proposal. In round two $49.99 and $50.00 stay on B1. Only $50.01 and $51.00 switch to online under B3.

```text
One-cent test | Synthetic orders after approval
                 $49.99  $50.00  $50.01  $51.00
Old rule           pass    pass    miss    miss
New rule on all    miss    miss    pass    pass
$50 or more        pass    miss    pass    pass
Over $50           pass    pass    pass    pass
```

The table compares four example rules. It says nothing about any model’s accuracy. Check the cited passage too. Someone can guess a note ID.

</details>

## What to try next

If every order uses pickup in round two, ask the reader to show B3. If it’s missing, check what reached the second tool. If the text arrived, ask which two orders straddle the boundary. If the right action cites B2, look at how you marked proposals.

For a two-person run, [check access first](8-team-check.md). Repeat the exercise tomorrow with a fresh chat to see which note the next session can still find.

The bakery example grew out of a [discussion about evaluating handoffs](https://github.com/thom7e/agentworkbench/discussions/9#discussioncomment-20786720).
