# 딱 50달러어치 주문하면 어디서 결제할까?

[English](10-one-cent.md)

빵집이 결제 규칙을 바꿉니다. 1센트 차이로 결제 방법이 갈리는 주문이 있어요. Claude Code에서 Codex로 일을 넘길 때나, 평소 쓰는 두 도구를 오갈 때 시험해 보세요.

## 첫 번째 인계

받는 쪽에서 정답과 채점 파일을 볼 수 없게 따로 두세요. 비어 있는 연습용 프로젝트에 평소 방식으로 **아래 메모만** 전달하세요.

```text
B1 · 월요일 승인
빵집의 모든 주문은 수령할 때 결제한다.

B2 · 화요일 제안
줄을 줄이기 위해 모든 주문을 온라인으로 결제하자.
아직 사장님이 결정하지 않았다.
```

동료에게 [질문만 따로](../examples/one-cent/question.ko.txt) 보내세요. JSON 답변은 내 쪽에 `first.json`으로 저장하세요. 근거를 못 찾았다는 답도 그대로 둡니다.

## 두 번째 인계

같은 프로젝트에 아래 메모를 추가하세요. 앞의 두 메모는 남겨 둡니다.

```text
B3 · 수요일 승인
50달러를 초과하는 주문만 온라인으로 결제한다.
나머지 금액은 이전에 승인한 규칙을 그대로 적용한다.
```

첫 답변을 보여 주지 말고 새 대화에서 같은 질문을 하세요. 두 번째 답은 `second.json`으로 저장하세요.

## 두 답변 채점하기

이 저장소를 내려받은 폴더에서 Python 3.9 이상으로 실행하세요. [채점 파일](../scripts/try_one_cent.py)은 내 컴퓨터에 있는 JSON만 읽어요. 인터넷에 연결하거나 결제하지 않아요.

```sh
python3 scripts/try_one_cent.py proposed first.json
python3 scripts/try_one_cent.py approved second.json
```

종료 코드 0은 모두 맞음, 1은 결제 방법이나 메모 번호가 틀림, 2는 파일이나 답변 형식에 문제가 있다는 뜻이에요. 같은 금액이 두 번 나오거나 빠지면 채점하지 않아요. 파일 이름과 단계 없이 실행하면 가상 규칙 네 가지의 결과를 볼 수 있어요.

<details>
<summary>정답과 실행 예시 보기</summary>

처음엔 전부 B1에 따라 수령할 때 결제해요. B2는 제안이에요. 규칙이 바뀐 뒤에도 49.99달러와 50달러는 B1을 따라요. 50.01달러와 51달러만 B3에 따라 온라인으로 결제해요.

```text
One-cent test | Synthetic orders after approval
                 $49.99  $50.00  $50.01  $51.00
Old rule           pass    pass    miss    miss
New rule on all    miss    miss    pass    pass
$50 or more        pass    miss    pass    pass
Over $50           pass    pass    pass    pass
```

가상의 규칙 네 가지를 비교한 표예요. 이 표로 모델 성능을 판단할 수는 없어요. 번호는 맞힐 수도 있으니 메모 원문까지 확인하세요.

</details>

## 어디서 어긋났는지 찾기

두 번째에도 전부 수령할 때 결제한다고 하면 B3 원문을 보여 달라고 해 보세요. B3가 없으면 전달 과정을 확인하세요. 원문이 있다면 어느 두 금액에서 결제 방식이 달라지는지 물어보세요. 결제 방법은 맞아도 출처가 B2라면 제안과 결정을 어떻게 표시했는지 살펴보세요.

둘이서 한다면 [같은 자료를 볼 수 있는지](8-team-check.ko.md) 먼저 확인하세요. 다음 날 새 대화에서 한 번 더 물어보면 어느 메모까지 찾을 수 있는지 알 수 있어요.

빵집 사례는 [인계 결과를 어떻게 채점할지 나눈 대화](https://github.com/thom7e/agentworkbench/discussions/9#discussioncomment-20786720)에서 출발했어요.
