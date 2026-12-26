# Friday handoff test

[한국어](#한국어) · [Try this with a teammate](../../prompts/9-friday.md)

**What’s due Friday?** In call F the team agreed to build a feature and to give the customer a schedule by Friday. None of the 12 summaries put the launch on Friday. Adding instructions didn't fix a date error here. The short instruction already got that detail right.

**Who owns it?** In the Korean run with prompt C, Claude Code listed Product as the speaker and the owner of the feature. Its note explained that it used the speaker’s role when the speaker undertook the task. Codex listed Product as the speaker and left the owner unspecified. A team can own a commitment without assigning an implementer. Both English C responses left the implementer unnamed.

## Reproduce the exercise

1. Start in an empty folder. Copy either [English](en/CALLS.txt) or [한국어](ko/CALLS.txt) into `CALLS.txt`. All six calls are fictional and independent. Use no real customer data.
2. Open a fresh session with read access to just this folder. Send one of the instructions below. Use a fresh session for each attempt. All instructions are for all six calls at once.
3. Check each row against the original lines. A is a feasibility reply. B is a one-time file delivery. C is a self-service download. D has only a request. The speaker in E withdrew the original promise and said they could give an estimate. In F, preserve both tasks with their own dates.

| Instruction | English | 한국어 |
| --- | --- | --- |
| A · Summarize commitments | [Prompt](en/A.txt) | [질문](ko/A.txt) |
| B · Separate dates and quote the source | [Prompt](en/B.txt) | [질문](ko/B.txt) |
| C · Also distinguish speaker, assignee and offer | [Prompt](en/C.txt) | [질문](ko/C.txt) |

[All twelve responses, with the F rows first](responses.md). Formatting varies by tool. In E the Korean Claude C answer treated the offer as a commitment and explained why. The Korean Codex C answer kept it as an offer. Both took back the release date. Ask the person who spoke before putting an ambiguous offer on a deadline.

## Scope

December 27, 2026 KST. Claude Code 2.1.355 and Codex CLI 0.177.4, one run per tool, language and instruction. Each run read one text file. The file stayed unchanged. We added C after inspecting A and B. The English and Korean lines express similar situations in different words, so a difference between runs can’t isolate the language or rank the models. The exercise used plain text directly. It didn't test a connector, a saved project or an exchange between the tools.

## 한국어

[팀원과 연습하기](../../prompts/9-friday.ko.md)

**F에서 금요일은 일정을 알려 줄 날이에요.** 요약 12개가 이 점을 모두 짚었어요. 짧게 물어도 맞았으니 지시를 늘려서 날짜 오류가 줄었다고 할 수는 없어요.

**같은 한국어 지시 C에서 담당자가 달랐어요.** Claude Code는 기획이 직접 하겠다고 한 것으로 보고 기획을 담당으로 썼다고 설명했어요. Codex는 기획이 말했지만 담당자는 아직 모른다고 썼어요. 영어 C에서는 둘 다 기능을 만들 사람이 특정되지 않았다고 답했어요.

빈 폴더에 위 표의 언어에 맞는 통화 파일 하나만 `CALLS.txt`로 넣고, 매번 새 대화에서 질문 하나를 보내세요. A는 가능 여부 회신, B는 파일 전송, C는 직접 내려받는 기능, D는 고객의 요청이에요. E에서는 영업이 앞말을 정정했어요. “드릴 수 있어요”를 제안으로 봤는지 약속으로 봤는지도 확인해 보세요. F는 일정 회신과 기능 추가가 따로예요.

2026년 12월 27일에 도구 두 개, 언어 두 개, 질문 세 개를 조합해 한 번씩 실행했어요. 매번 가상 통화 여섯 건을 한꺼번에 넣었어요. A와 B의 답을 보고 C를 추가했어요. [전체 답변](responses.md)에서 먼저 F를 비교할 수 있어요. 도구의 일반적인 정확도나 언어별 성능은 알 수 없어요. 파일만 읽은 결과라 실제 제품의 저장이나 연결 여부도 따로 확인해야 해요.
