# 4. Carry on after a usage limit

[한국어](#한국어)

1. Find the old session with `claude --resume` or `codex resume`. In a local note, write down the goal, what the agent said it changed and what you still need to check.
2. Keep only what you have permission to share. Remove passwords, API keys, personal details, customer data and raw logs. If you can’t share the repo with the second tool, stop here.
3. Open the other agent in the same folder. Put your edited note below this prompt. Check its summary before you let it edit.

> Example note for the [search exercise](7-keep-going.md). Clearing the search box should empty the list. The agent says it added a test. Check whether the test actually clears the box.

```text
My other coding
agent hit its usage
limit. Below is the
end of that session.
Don't edit anything
yet. Compare it with
the current branch
and the uncommitted
changes, then tell
me the goal, what we
agreed and why,
what's half finished
and the next step.
If the session and
the files disagree,
show me both. Ask me
about anything
important that seems
to be missing.
```

## 한국어

1. `claude --resume`이나 `codex resume`으로 하던 세션을 찾으세요. 기기의 메모장에 목표, 에이전트가 고쳤다고 한 것, 아직 확인할 일을 적으세요.
2. 공유해도 되는 내용만 남기세요. 비밀번호, API 키, 개인정보, 고객 정보, 로그 원문은 지우세요. 다른 도구에 이 코드를 보여 줄 권한이 없다면 여기서 멈추세요.
3. 같은 폴더에서 다른 에이전트를 열고 아래 프롬프트 밑에 정리한 메모를 붙여 넣으세요. 요약을 확인한 뒤에 수정을 맡기세요.

> [검색 실습](7-keep-going.md)에 쓸 메모 예시입니다. 검색어를 지우면 결과 목록이 비어야 해요. 에이전트는 테스트를 추가했다고 했어요. 그 테스트가 실제로 검색어를 지우는지 확인해 주세요.

```text
쓰던 코딩 에이전트의
사용량 한도가 찼어.
아래는 그 세션의
끝부분이야. 아직
아무것도 고치지 마. 지금
브랜치와 커밋하지 않은
변경 사항을 세션 내용과
견줘 보고, 목표, 동의한
것과 그 이유, 반쯤 끝난
일, 다음에 할 일을 말해
줘. 세션과 파일이 다르면
둘 다 보여 줘. 중요한데
빠진 것 같은 내용은
나한테 물어봐 줘.
```
