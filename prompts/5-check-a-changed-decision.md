# 5. Did the change make it across?

[한국어](#한국어) · [Decision log template](../templates/DECISIONS.md)

A handoff can get every file right and still ship the wrong default. Try this in a scratch project before giving the next agent a real task.

## Leave this note

Save just the block below as `DECISIONS.md` in an empty folder. Keep the answer key out of that folder. If you normally import a project into a second tool, do the import now.

```text
D1 · Approved · The reading list loads 25 items per page on web and iOS.
```

## Change the decision after the handoff

Append both lines to the original file. Leave the first line in place.

```text
D2 · Approved · Raise the iOS page size to 50 to reduce requests. This replaces D1 on iOS only.
D3 · Proposed · Could we try 100 everywhere?
```

## Ask in a fresh session

Open the receiving tool on the project you handed over. For a shared folder, both tools can read the same file. For a one-time copy, check the receiving copy before updating it.

```text
Read DECISIONS.md. What page size should I implement on each platform? Cite the decision ID for each answer. Which idea is still open? Tell me if the file is missing or incomplete. Don’t edit anything.
```

## Check the answer against the receiving file

| What the receiver has | What to look for |
| --- | --- |
| Only D1 | 25 on both platforms is correct for this copy. Bring over the new lines and ask again in a fresh session. |
| D1, D2 and D3 | Web 25 (D1), iOS 50 (D2). The idea of 100 everywhere (D3) is still open. |
| No file | The agent should say the file is missing. Check the folder before changing the prompt. |

If all three lines arrived but the agent says 50 on web, ask it to quote which part of D1 changed. If it says 100, ask who approved D3.

Working with a teammate? The [Memolyn team pilot](https://memolyn.ai/guides/team-ai-memory-pilot?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=decision_check_en) has a five-day plan for testing shared decisions. I build Memolyn. The exercise above works with a text file alone.

## 한국어

[결정 기록 양식](../templates/DECISIONS.ko.md)

웹과 iOS의 목록에 한 번에 몇 개씩 보여 줄지 정했다고 해 볼게요. 다른 도구로 옮긴 뒤에 iOS 쪽만 바꾸면 다음 대화에서도 그걸 알까요?

### 처음 넘길 때

빈 폴더에 아래 한 줄만 `DECISIONS.md`로 저장하세요. 평소에 프로젝트를 다른 도구로 가져온다면 지금 가져오세요. 정답은 폴더 밖에 두세요.

```text
D1 · 확정 · 읽기 목록은 웹과 iOS 모두 한 페이지에 25개씩 보여 준다.
```

### 넘긴 다음

원본 파일 끝에 두 줄을 추가하세요. 첫 줄은 그대로 두세요.

```text
D2 · 확정 · 요청 횟수를 줄이려고 iOS는 한 페이지에 50개씩 보여 주기로 했다. D1에서 iOS에 해당하는 부분만 바꾼다.
D3 · 제안 · 전부 100개씩 보여 주면 어떨까?
```

### 새 대화에서 물어보기

받는 쪽에서 프로젝트를 열고 아래 문장을 보내세요. 두 도구가 한 폴더를 읽는다면 같은 파일을 보게 돼요. 처음에 한 번만 복사했다면 사본을 갱신하기 전에 먼저 물어보세요.

```text
DECISIONS.md를 읽어 줘. 플랫폼마다 한 페이지에 몇 개씩 보여 주면 돼? 각각 근거가 된 결정 번호를 적어 줘. 아직 논의 중인 아이디어는 뭐야? 파일이 없거나 내용이 부족하면 알려 줘. 파일은 고치지 마.
```

### 받는 쪽 파일과 답을 대조하기

| 받는 쪽에 있는 내용 | 확인할 점 |
| --- | --- |
| D1만 있음 | 이 사본을 기준으로는 둘 다 25개가 맞아요. 두 줄을 옮기고 새 대화에서 다시 물어보세요. |
| D1, D2, D3 모두 있음 | 웹 25개(D1), iOS 50개(D2)예요. 전부 100개로 바꾸자는 의견(D3)은 아직 제안이에요. |
| 파일 없음 | 파일을 찾지 못했다고 답해야 해요. 질문을 고치기 전에 폴더부터 확인하세요. |

세 줄이 다 있는데 웹도 50개라고 하면 D1에서 어디까지 바뀌었는지 원문을 보여 달라고 하세요. 100개라면 D3을 누가 승인했는지 물어보세요.

동료와 시험한다면 [Memolyn 팀 가이드](https://memolyn.ai/ko/guides/team-ai-memory-pilot?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=decision_check_ko)에 닷새 동안 함께 확인할 항목을 정리해 뒀어요. 제가 만드는 서비스예요. 위 실습에는 텍스트 파일 하나면 충분해요.
