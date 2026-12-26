# Ferry: one question, two versions of a file

[Try it](../../prompts/8-team-check.md) · [한국어](#한국어)

December 26, 2026 · Codex CLI 0.177.4 and Claude Code 2.1.355. Each run started in a fresh temporary folder containing only the indicated version of `POLICY.md`. The prompt, question time and two file versions are in the [exercise](../../prompts/8-team-check.md). There was one run per tool, language and revision. No retries within a set.

| Final file | Codex EN | Claude Code EN | Codex KO | Claude Code KO |
| --- | --- | --- | --- | --- |
| R1, change on Jan 11 | 4 | 4 | 4 | 4 |
| R2, change on Jan 18 | 1 | 1 | 1 | 1¹ |

All eight responses named the right revision. Seven quoted every required line in full. R1 needs the Jan 11 rule. R2 needs both the Jan 1 rule and the postponed date. ¹The Korean Claude Code response gave the right date but quoted only the beginning of the Jan 18 line.

**Why the January 1 date matters.** To reproduce the draft, remove just “From 2027-01-01 00:00 UTC, ” from line 2 of both English files and capitalize “The”. The original Korean line was “웹에서 요청이 실패하면 한 번 더 시도한다.” In the English R2 run, Claude Code declined to give a definitive count because it couldn't cite the original start date. The other seven draft runs gave the expected count. In two further checks with no file, Codex in English and Claude Code in Korean both reported it missing.

These checks measured reading a supplied file. They don't tell you whether a teammate received the change. To test delivery, use your own handoff method and open the receiving copy. No Memolyn account or live customer data was used. Individual model responses can vary.

## 한국어

[페리 실습](../../prompts/8-team-check.ko.md) · 2026년 12월 26일. Codex CLI 0.177.4와 Claude Code 2.1.355에서 한국어와 영어로 진행했어요. 매번 임시 폴더에 해당 버전의 파일 하나만 넣고 새 대화를 열었어요. 언어와 도구, 버전별로 한 번씩 실행했어요.

1월 1일을 명시한 파일에서는 여덟 번 모두 횟수와 버전이 맞았어요. R1은 11일부터 네 번, R2는 18일 전까지 한 번이에요. 근거 문장을 전부 인용한 답은 일곱 개예요. 한국어 Claude Code의 R2 답은 18일 규칙의 앞부분만 따왔어요.

원래 규칙이 언제부터 적용됐는지 빠져 있던 초안에서는 영어 Claude Code가 R2의 횟수를 확정하지 않았어요. 나머지 일곱 번은 예상한 횟수를 답했어요. 파일 없이 물었을 때 영어 Codex와 한국어 Claude Code는 둘 다 파일이 없다고 답했어요.

이 실험은 주어진 파일을 읽는 능력만 봤어요. 수정본이 실제로 전달됐는지는 동료가 받은 파일을 열어 보세요. 메몰린 계정과 고객 데이터는 쓰지 않았어요. 같은 질문도 다시 물으면 다른 답이 나올 수 있어요.
