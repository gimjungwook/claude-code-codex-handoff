# Claude Code와 Codex 사이에서 작업 옮기기

가져오기 명령어, 인계 프롬프트, 채워 쓰는 양식, 그리고 다음 에이전트에게 변경 사항이 정말 넘어갔는지 확인하는 작은 스크립트예요. Claude Code에서 Codex로 옮길 때, 반대로 옮길 때, 한 프로젝트에서 둘을 함께 쓸 때 쓰세요.

[English](README.md) · MIT 라이선스 · 양식과 Git 검사는 오프라인에서도 쓸 수 있어요

## 내 상황 고르기

| 하려는 일 | 쓸 것 |
| --- | --- |
| Claude Code에서 Codex로 옮기기 | [Codex의 `/import`](#claude-code에서-codex로), 그다음 [프롬프트 1](#1-떠나는-에이전트에게-인계-메모를-부탁하기) |
| Codex에서 Claude Code로 옮기기 | [`claude import codex`](#codex에서-claude-code로), 그다음 [프롬프트 1](#1-떠나는-에이전트에게-인계-메모를-부탁하기) |
| 동료가 휴대폰으로 결정을 확인해야 할 때 | [정한 것과 아직 안 정한 것 구별하기](prompts/14-phone.ko.md) |
| 나만 찾을 수 있는 기록 | [동료가 앱에서 먼저 확인할 것](#내-ai는-찾는데-동료의-ai는-왜-못-찾을까요) |
| 저장했다고 했는데 새 대화에서 못 찾을 때 | [정답을 뺀 질문으로 확인하기](#ai가-저장했다고-하면) |
| T3 Code에서 모델을 바꿨더니 결정이 빠졌을 때 | [빠진 대화 찾기와 전환 직전 요약](prompts/12-t3-code.ko.md) |
| 한쪽 사용량 한도가 찼을 때 | [다른 쪽에서 이어서 하기](#한도가-찼을-때) |
| 테스트는 통과했는데 새 테스트가 있긴 한 걸까? | [파일 세 개로 ‘계속해’ 실험하기](prompts/7-keep-going.md#한국어) |
| 고객과 한 약속을 개발팀에 넘기기 | [금요일까지 뭘 하기로 했을까요?](prompts/9-friday.ko.md) |
| 승인된 예외가 한 가지일 때 | [1센트 차이로 결제 방법이 바뀌는 주문 찾기](prompts/10-one-cent.ko.md) |
| 규칙이 바뀐 뒤에도 동료의 AI가 예전 답을 줄 때 | [두 버전으로 확인하기](prompts/8-team-check.ko.md) · [동료에게 보낼 질문](examples/ferry/question.ko.txt) |
| 동료도 같은 파일을 보고 있는지 확인하기 | [질문만 보내기](prompts/read-check.ko.md) · [연습 준비하기](examples/reader/README.md#한국어) |
| 두 작업 폴더에서 AI 답이 다를 때 | [Git 워크트리에서 확정한 규칙과 실험을 구별하기](prompts/13-worktrees.ko.md) |
| 수정하던 중에 넘기기 | [HANDOFF.ko.md](templates/HANDOFF.ko.md)와 [check_handoff.py](#변경-사항이-넘어갔는지-확인하기) |
| 한 프로젝트에서 둘 다 쓰기 | [규칙은 한 벌로](#한-프로젝트에서-둘-다-쓰기), 결정은 [결정 기록](templates/DECISIONS.ko.md)으로 |
| 새 대화에서 방금 저장한 결정을 찾을 수 있을까? | [앱 하나로 확인하기](#파일로-부족해질-때) |
| 몇 주 전에 정한 것 찾기 | [프롬프트 3](prompts/3-list-old-decisions.md) |
| 가져온 뒤 결정이 바뀌었을 때 | [받는 쪽에 어디까지 반영됐는지 확인하기](prompts/5-check-a-changed-decision.md#한국어) |
| 같은 커밋인데 설정값이 다를 때 | [시작 폴더 확인하기](prompts/6-starting-folder.md#한국어) |
| 이슈는 닫혔는데 실제로 끝난 일은 뭘까? | [이슈 인계 양식 복사하기](templates/ISSUE.ko.md) |

## Codex CLI에서 확인하기

[읽기 목록 실습](prompts/5-check-a-changed-decision.md#한국어)에서 원본만 고친 다음, **받는 쪽 폴더**에서 터미널을 여세요. Codex CLI를 설치하고 로그인했다면 아래 명령으로 새 대화를 시작할 수 있어요.

```sh
codex --cd "$PWD" --sandbox read-only
```

> 이 폴더의 DECISIONS.md만 읽어 줘. 파일이 없으면 거기서 멈춰. 웹이랑 iOS에서 한 페이지에 각각 몇 개씩 보여 주기로 했어? 근거가 된 결정 번호랑 아직 제안으로 남은 것도 알려 줘.

둘 다 25개라고 나오면 받는 쪽 파일부터 열어 보세요. D1만 넘어왔다면 그 답이 맞아요. D2까지 있으면 iOS만 50개예요. D3는 아직 제안이고요.

## Claude Code에서 Codex로

1. 프로젝트 폴더에서 Codex를 열어요.
2. `/import`를 입력하고 **Claude Code**를 골라요.
3. 가져올 설정, 프로젝트 파일, 최근 대화를 골라요.

지침, 스킬, 훅, MCP 서버, 프로젝트 메모리, 최근 30일 대화가 넘어와요. Claude Code 설정은 그대로 남아요. ChatGPT 데스크톱 앱에서는 **설정 → 가져오기**에 있어요.

Codex에게 진짜 일을 맡기기 전에 확인하세요.

- **AGENTS.md** 지침 파일을 합쳐 32KiB가 되면, 한도를 늘리지 않는 한 Codex는 그 뒤 파일을 더 읽지 않아요. 긴 파일은 줄이거나 폴더별로 나누세요.
- **MCP 서버와 플러그인** 다시 로그인해야 할 수 있어요.
- **훅** 다르게 동작할 수 있으니 한 번씩 돌려 보세요.
- **프로젝트 메모리** Codex의 메모리는 기본으로 꺼져 있어요. 데스크톱 앱의 설정 → 개인 맞춤 설정에서 켜세요.

## Codex에서 Claude Code로

```sh
claude import codex --dry-run   # 찾은 것만 보여 주고 아무것도 쓰지 않아요
claude import codex             # 가져올 것을 골라요
```

Claude Code 2.1.213 이상이 필요해요. 지침, MCP 서버, 스킬, 명령어, 서브에이전트를 가져와요. 대화는 Codex에 남으니 떠나기 전에 프롬프트 1을 보내세요. 가져온 뒤에는 `/mcp`로 서버를 하나씩 확인하고, 로그인하라고 하면 로그인하세요.

채팅 앱을 쓰고 있나요? [ChatGPT에서 Claude로 기억을 옮기기 전후에 같은 질문을 해 보세요](prompts/11-claude-memory-import.ko.md).

## 가져오기로 넘어오지 않는 것

가져오기는 파일을 옮겨요. 어떤 의견에 동의했는지, 무엇을 해 보고 버렸는지, 무엇이 반쯤 남았는지는 몰라요. 이 두 프롬프트가 그 부분을 맡아요.

### 1. 떠나는 에이전트에게 인계 메모를 부탁하기

```text
이 프로젝트를 [Codex / Claude Code]로 옮길 거야. 새 에이전트가 코드만 보고는 알 수 없는 것만 담아 HANDOFF.md를 써 줘. 이번 대화, 네가 기억하는 이 프로젝트 내용, AGENTS.md나 CLAUDE.md, 최근 커밋을 참고해.

먼저 결정한 것을 10개까지 이유와 함께 적고, 날짜를 찾을 수 있으면 날짜도 적어 줘. 내가 동의한 것만 결정으로 쳐. 그다음 해 봤다가 그만둔 것과 실패한 이유를 적어 줘. 그다음 아직 끝나지 않은 일과 다음에 돌릴 명령이나 시험을 적어 줘. 결론이 안 난 의견은 따로 모아 줘.

명령을 어느 폴더에서 실행했는지가 중요하면 공유해도 되는 상대 경로만 적어 줘. 비공개 경로라면 직접 확인할 항목이라고 표시해 줘. 짐작한 것은 짐작이라고 표시해. 비밀번호, 키, 개인정보는 빼고, 다른 파일은 바꾸지 마.
```

넘기기 전에 직접 읽어 보세요. 잘못 짐작한 것은 고치고, 남에게 보이면 안 되는 것은 지우세요.

### 2. 다음 에이전트는 남은 일 하나로 시작하기

```text
AGENTS.md와 HANDOFF.md를 읽고 지금 브랜치를 살펴봐. 아직 아무것도 고치지 마. 남은 일이 무엇인지, 이미 제외한 방법과 그 이유는 무엇인지, 다음 수정이 맞다는 걸 어떻게 증명할지 말해 줘. 메모와 코드가 다르면 둘 다 보여 줘.
```

2026년 12월 23일에 작은 예제 프로젝트에서 두 프롬프트를 양쪽 방향으로 돌려 봤어요. 다음 에이전트는 아무것도 고치기 전에 빠진 시험부터 짚었어요.

## 한도가 찼을 때

Claude Code는 Claude 한도를, Codex는 ChatGPT 한도를 써요. 그래서 한쪽이 막혀도 보통 다른 쪽이 이어받을 수 있어요. 같은 폴더에서 계속하세요. 커밋하지 않은 변경 사항이 그 폴더에 있어요.

1. `claude --resume`이나 `codex resume`으로 하던 세션을 찾으세요. 기기의 메모장에 목표, 에이전트가 고쳤다고 한 것, 아직 확인할 일을 적으세요.
2. 공유해도 되는 내용만 남기세요. 비밀번호, API 키, 개인정보, 고객 정보, 로그 원문은 지우세요. 다른 도구에 이 코드를 보여 줄 권한이 없다면 여기서 멈추세요.
3. 같은 폴더에서 다른 에이전트를 열고 아래 프롬프트 밑에 정리한 메모를 붙여 넣으세요. 요약을 확인한 뒤에 수정을 맡기세요.

> [검색 실습](prompts/7-keep-going.md)에 쓸 메모 예시입니다. 검색어를 지우면 결과 목록이 비어야 해요. 에이전트는 테스트를 추가했다고 했어요. 그 테스트가 실제로 검색어를 지우는지 확인해 주세요.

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

2026년 12월 23일에 일부러 이런 상황을 만들어 시험했어요. 붙여 넣은 세션은 시험을 추가했다고 말했지만 실제로는 없었어요. Codex(GPT-6.2 Sol)와 Claude Code(Claude Opus 5.6) 모두 아무것도 고치기 전에 그걸 짚어 냈어요.

**그냥 ‘계속해’라고만 하면요?** 12월 26일에는 영어로 ‘keep going’만 붙여도 두 도구가 세 번씩 모두 빠진 테스트를 찾아냈어요. [테스트가 있는 경우와 없는 경우를 직접 비교해 보세요.](prompts/7-keep-going.md#한국어)

한도까지 몇 분 남았다면 [프롬프트 1](#1-떠나는-에이전트에게-인계-메모를-부탁하기)을 먼저 보내세요. 에이전트가 기억하고 있을 때 쓴 메모가 더 정확해요.

## 변경 사항이 넘어갔는지 확인하기

새 작업 폴더는 깨끗하고 커밋도 맞는데 수정한 내용만 없을 수 있어요. 커밋하지 않은 작업은 만든 폴더에만 남기 때문이에요.

[check_handoff.py](scripts/check_handoff.py)를 두 저장소 바깥에 저장하고 각 작업 폴더에서 돌리세요.

```sh
python3 ~/check_handoff.py             # 보내는 쪽 폴더에서. 한 줄이 나와요
python3 ~/check_handoff.py --compare   # 받는 쪽 폴더에서. 그 줄을 붙여 넣어요
```

```text
REVIEW. Same commit, local changes present.
Sender   tracked=1 untracked=1 conflicts=0
Receiver tracked=0 untracked=0 conflicts=0
Check the files locally. Equal counts can hide different edits.
```

내 컴퓨터의 Git만 부르고, 파일 이름이나 내용, 경로, 브랜치 이름은 출력하지 않아요. 스테이징, 커밋, 업로드도 하지 않아요. Python 3.8 이상과 최근 Git만 있으면 돼요.

파일 내용이 같은데도 커밋이 달라지는 경우가 궁금하면 빈 폴더에서 [try_review.py](scripts/try_review.py)를 돌려 보세요. 임시 저장소를 만들어 결과를 보여 주고 지워요.

**Windows에서는 `Script example, staged modes: 100755 100644`가 마지막 줄이면 정상이에요.** 파일 내용은 같아도 Git에 기록한 실행 권한이 달라요. macOS와 Linux에서는 두 파일을 직접 실행해 봐요. 한쪽은 `ready`, 다른 쪽은 `Permission denied`가 나와요. [CodeVibe 팀이 Windows Server 2025에서 확인한 결과](https://github.com/openai/codex/discussions/69423#discussioncomment-20669077)도 볼 수 있어요.

## 한 프로젝트에서 둘 다 쓰기

- **규칙** `AGENTS.md`에 모으세요. Codex가 읽고, Claude Code 2.1.277부터는 프로젝트에 `CLAUDE.md`가 없으면 이 파일을 읽어요. 두 파일이 다 있으면 `CLAUDE.md`에 `@AGENTS.md` 한 줄만 두세요. 그러면 고칠 파일이 하나예요. 시작용 파일은 [templates](templates)에 있어요.
- **결정** 한쪽에서 정한 것은 저절로 다른 쪽에 가지 않아요. 둘 다 열 수 있는 [결정 기록](templates/DECISIONS.ko.md)을 두고, 새 결정이 나오면 옛 결정에 "대체됨"이라고 표시하세요. [바뀐 규칙이 동료에게도 보이는지 확인해 보세요.](prompts/8-team-check.ko.md)
- **수정** 한 작업 폴더에서는 한 번에 한 에이전트만 쓰게 하세요.

## AI가 저장했다고 하면

“왜 K 선반으로 옮겼어?”라고 물으면 선반 번호를 알려 준 셈이에요. 새 대화에선 박스 번호만 주고 어디서 찾았는지도 물어보세요.

[연습 파일 열기](examples/box.html) → **Download raw file**을 눌러 AI가 작업하는 폴더 밖에 저장하세요. 브라우저로 열면 매번 다른 박스 번호와 선반, 옮긴 이유가 나와요. 연습 파일 자체는 오프라인에서 작동해요.

1. AI가 쓸 수 있는 빈 연습 프로젝트에서 첫 문장을 보내고, 기록이 실제로 생겼는지 직접 열어 보세요.
2. **질문 저장 (.txt)**으로 받은 파일만 동료에게 건네세요. 동료가 같은 프로젝트를 열 수 있는지 먼저 확인하세요. 혼자라면 다른 AI나 새 대화에 질문을 보내세요.
3. 선반 번호와 이유를 맞혀도 원본을 열 수 없다면 아직 확인할 게 남았어요. 답에 나온 기록과 처음 저장한 기록의 박스 번호를 비교하세요. 새로 고침하면 박스 번호가 바뀌니 질문 파일을 보관하세요.
4. 내일 다시 해 보려면 **내일 일정 파일 받기 (.ics)**를 누르세요. 캘린더에서 시간을 확인하고 저장하면 돼요. 내일 새 대화에 일정 설명란의 질문만 보내세요. 팀원의 캘린더에는 아무것도 추가되지 않아요.

### 내 AI는 찾는데 동료의 AI는 왜 못 찾을까요?

동료에게 먼저 앱에서 같은 기록을 열어 달라고 하세요. 기록이 안 보이면 초대를 받은 주소로 로그인했는지, 초대를 수락했는지부터 봐요. 기록이 보이면 새 대화의 AI가 그 프로젝트를 골랐는지 확인하세요. 원래 질문에 정답을 넣거나 동료에게 편집 권한을 줄 필요는 없어요. [메몰린에서 보기 권한으로 실습하기](https://memolyn.ai/ko/teams?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=viewer_help_ko#pair-check)

파일 없이 하려면 아래 카이트 예시를 쓰세요.

## 파일로 부족해질 때

**저장소를 열지 않고도 지난 결정을 찾을 수 있을까요?**

새 대화에서 저장소를 열 수 있어도 내 컴퓨터에만 남은 변경 사항은 빠질 수 있어요. 한 번만 넘길 거라면 상대가 볼 수 있는 내용인지 확인하고 `DECISIONS.md`에서 필요한 부분만 보내세요.

처음엔 앱 하나면 돼요. 제가 만드는 [메몰린](https://memolyn.ai/ko/integrations/claude-code?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=first_recall_ko)에서 빈 연습 프로젝트를 만들고 지금 쓰는 앱을 연결하세요. 위의 파일 실습은 따로 가입할 필요가 없어요.

**첫 대화에서** 가상의 시제품 카이트에 쓸 색과 그 이유를 직접 정하세요. 아래 두 칸을 채워서 보내고 저장된 기록을 열어 보세요.

> 내가 고른 메몰린 연습 프로젝트에만 이 결정을 저장해 줘. 카이트에 쓸 색은 [색]으로 정했어. [이유] 때문이야. 어느 프로젝트인지 모르면 먼저 물어봐.

**같은 앱에서 새 대화**를 여세요. 같은 연습 프로젝트를 고르고 아래 질문만 보내세요.

> 내가 고른 메몰린 연습 프로젝트에서만 찾아줘. 카이트는 무슨 색으로 하기로 했어? 왜 그 색을 골랐어? 근거가 된 기록을 보여 줘. 못 찾으면 그렇다고 말해 줘. 저장하거나 수정하지 마.

색은 우연히 맞힐 수도 있어요. 이유가 맞는지, 답에 나온 기록이 실제로 열리는지도 보세요. 다시 저장하기 전에 [연결과 프로젝트를 확인하세요](https://memolyn.ai/ko/guides/mcp-memory-not-found?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=recall_help_ko).

내일 새 대화에서 같은 질문을 해 보세요. 도구를 바꿀 때는 두 번째 앱에 같은 프로젝트의 읽기 권한이 있는지 확인하고 질문만 보내세요.

## 더 자세한 가이드

- [Claude Code에서 Codex로 옮기기](https://memolyn.ai/ko/guides/claude-code-to-codex)
- [Codex에서 Claude Code로 옮기기](https://memolyn.ai/ko/guides/codex-to-claude-code)
- [작업 중간에 넘기는 인계 양식](https://memolyn.ai/ko/guides/claude-code-codex-handoff)
- [지난 ChatGPT·Claude 대화에서 정한 것 찾기](https://memolyn.ai/ko/guides/find-old-chatgpt-claude-chats)
- [결정 기록 양식과 무료 엑셀 파일](https://memolyn.ai/ko/guides/decision-log-template)

## 출처

2026년 12월 23일에 읽었어요. 명령어는 바뀔 수 있으니 다르게 보이면 원문을 확인하세요.

- OpenAI [가져오기](https://learn.chatgpt.com/docs/import), [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- Anthropic [Claude Code 명령어](https://code.claude.com/docs/en/commands), [메모리](https://code.claude.com/docs/en/memory)

스테이징한 파일과 실행 권한 사례를 알려 주고 Debian 12에서 스크립트를 돌려 준 [hendryyeh 님과 다른 분들](https://github.com/openai/codex/discussions/69423)께 감사해요. 빠진 경우를 찾으면 이슈로 알려 주세요.
