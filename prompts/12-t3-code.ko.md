# T3 Code에서 모델을 바꿨더니 결정한 내용이 사라졌어요

[English](12-t3-code.md) · [이미 사용 한도가 찼다면](../README.ko.md#한도가-찼을-때)

읽기 목록은 최근에 저장한 글부터 보여 주기로 했어요. 그런데 모델을 바꾸니 제목순으로 정렬하겠대요. 코드를 고치기 전에 이 질문부터 보내 보세요.

```text
읽기 목록 정렬은
어떻게 하기로 했지?
이 대화에서 결정과
이유를 찾아 줘.
출처도 보여 줘.
못 찾은 건 모른다고
해 줘. 코드는
아직 고치지 마.
```

T3 Code v0.1.18은 모델을 바꿀 때 대화의 일부만 먼저 넘겨요. 새 모델이 [빠진 메시지를 찾아볼 수 있어요](https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/portable-handoffs.md#L5-L12). 못 찾으면 원문을 확인하고 필요한 부분만 건네세요. 비밀번호, 개인정보, 고객 자료는 빼 주세요.

## 다음에 모델을 바꾸기 직전

기존 모델이 아직 답할 수 있을 때 아래 문장을 보내세요. 요약에서 틀린 부분을 바로잡고 모델을 바꾸면 돼요.

```text
목표와 결정한 내용,
어떤 방법을 왜
뺐는지 적어 줘.
마지막 테스트
결과와
다음에 확인할 것도
알려 줘. 확인하지
못한 건 표시해 줘.
100단어면 돼.
```

자주 쓰면 위 문장을 `handoff`라는 로컬 스킬로 저장해 두세요. T3 Code 입력창에 `:handoff`를 치고 스킬을 고르면 [지시문이 들어와요](https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/docs/user/composer.md#L167-L173). 내용을 확인한 다음 직접 전송하세요.

## 한도를 올리면 더 많이 넘어갈까요?

이번 실험에선 **세 설정 모두 202개 중 같은 54개**가 넘어갔어요. 결정이 담긴 40번째 메시지는 매번 빠졌어요. 마지막 답에 그 결정을 한 번 더 적었더니 처음 넘어간 대화에 결정이 남았어요.

| 토큰 설정 | 바이트 상한 | 40번째에만 적음 | 마지막 답에도 적음 |
| ---: | ---: | --- | --- |
| 16,000 | 64,000 | 빠짐 | 남음 |
| 32,000 | 64,000 | 빠짐 | 남음 |
| 64,000 | 64,000 | 빠짐 | 남음 |

[설정값의 네 배와 64,000 중 작은 값](https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/packages/provider-core/src/server/handoffBudget.ts#L110-L112)이 바이트 상한이에요. [메시지를 고를 때](https://github.com/pingdotgg/t3code/blob/54edf6af83e72fefa86c2977afdd762b9075101c/packages/provider-core/src/server/handoffBudget.ts#L335-L352) 모델의 마지막 답을 먼저 챙겨요. 메시지 길이와 남은 공간에 따라 개수는 달라져요.

**직접 확인하기.** [가상 대화](../scripts/try_t3_handoff.mjs)는 1,024바이트짜리 메시지 198개와 짧은 메시지 4개로 구성했어요. v0.1.18의 `handoffBudget.ts` 모듈을 `checkHandoff`에 넘기면 메시지 번호와 본문을 확인해요. 모델을 호출하지 않고 대화 선택 로직만 시험했어요. 처음에 빠진 내용도 나중에 찾을 수 있어요.

**동료도 같은 답을 받을까요?** 둘이 볼 수 있는 빈 연습 프로젝트에 가상의 정렬 규칙과 이유를 저장하세요. 새 대화에 첫 질문을 보내고 동료에게도 질문만 건네세요. 둘이 받은 답을 원문과 대조해 보세요. 제가 만드는 Memolyn의 [무료 팀 실습표](https://memolyn.ai/ko/guides/team-ai-memory-pilot?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=t3_switch_ko)에 결과를 나란히 적을 수 있어요.
