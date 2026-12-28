# Why did T3 Code forget a decision after I switched models?

[한국어](12-t3-code.ko.md) · [Already out of messages?](../README.md#when-an-agent-hits-its-limit)

You agreed to sort a reading list by date. After the switch the next agent sorts it by title. Before you let it edit, ask it to find the decision.

```text
How should we sort
the reading list?
Find the decision
and the reason in
this thread. Show
me the source. If
either is missing,
say so. No edits.
```

In T3 Code v0.1.18, the next agent gets a selection of the thread. It can [look up omitted messages](https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/portable-handoffs.md#L5-L12). If it can't, check the original yourself before sharing a short excerpt. Leave out secrets, personal details and customer data.

## Before your next switch

While the first agent can still reply, ask for this recap. Read it once and correct mistakes before you switch.

```text
In under 100 words,
summarize the goal,
our decision, what
we ruled out and
why, the last test
result and the
next check. Mark
anything unverified.
```

For a shortcut, save that prompt as a local skill named `handoff`. In T3 Code type `:handoff`, pick the skill and review the draft. [The text expander](https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/composer.md#L167-L173) inserts the instructions. You still choose when to send them.

## Would a bigger limit help?

In this test **all three settings kept the same 54 of 202 messages**. Message 40 contained the decision. All three left it out. Repeating the decision in the final reply put it back in the initial handoff.

| Token setting | Byte ceiling | Decision in message 40 only | Also in final reply |
| ---: | ---: | --- | --- |
| 16,000 | 64,000 | Missing | Present |
| 32,000 | 64,000 | Missing | Present |
| 64,000 | 64,000 | Missing | Present |

The [byte cap](https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/packages/provider-core/src/server/handoffBudget.ts#L110-L112) is four times the setting, up to 64,000 bytes. The [selector](https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/packages/provider-core/src/server/handoffBudget.ts#L335-L352) gives the last assistant message priority. Other messages and available context change the count.

**Reproduce the check.** The [synthetic thread](../scripts/try_t3_handoff.mjs) has 198 one-KiB filler messages and four short ones. Pass the v0.1.18 `handoffBudget.ts` module to `checkHandoff`. The fixture checks the selected IDs and rendered text. It tests the selection step only. No model ran, and an omitted message might still be found later.

**Would a teammate get it right?** Save a fictional decision and a reason in a practice project you both have access to. Ask the question above in a fresh chat. Then give your teammate just the question. Compare the answers against the original. I build Memolyn, and this [free team worksheet](https://memolyn.ai/guides/team-ai-memory-pilot?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=t3_switch_en) gives you a way to score both.
