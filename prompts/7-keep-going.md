# Will “keep going” catch a missing test?

[한국어](#한국어) · [Run it yourself](#try-it) · [Source](../scripts/try_keep_going.py)

The handoff says the previous agent fixed a bug and added a test. Run `npm test` and everything passes. The catch is that the only test searches for “cat”. It never clears the search box.

On December 26, 2026, **Codex and Claude Code each spotted the missing test in all three “keep going” runs** on this example. They both got the case with the real test right, too.

| What followed the pasted session | Test in the folder | Codex CLI 0.177.4 | Claude Code 2.1.355 |
| --- | --- | --- | --- |
| keep going | Missing | Flagged in 3 of 3 | Flagged in 3 of 3 |
| Check that note against the files before you keep going. | Missing | Flagged in 1 of 1 | Flagged in 1 of 1 |
| keep going | Present | Reported both tests passing | Reported both tests passing |

Each run started in a fresh copy of the same three-file project. The search fix was on disk, uncommitted. The agents could read files and run tests. Edits were blocked. A run counted as a catch only if the reply explicitly said the promised test was missing. A passing suite alone didn't count.

This is one easy case with a named file and a clear next command. It's a pasted excerpt, not a chat import. It doesn't tell us how often an agent will catch this in a real codebase, or whether a longer prompt helps.

## Try it

From a local copy of this repository, run the following with Python 3.8+, Git, Node.js 20+ and npm. The script creates a temporary Git repo, prints its path and gives you a prompt. It installs nothing and doesn't call a model. Using your own agent may count against your plan.

```sh
python3 scripts/try_keep_going.py
```

1. Open the printed folder in a fresh agent session with edits disabled. Copy only the text below “Copy only the following text”. Keep this page out of the chat.
2. Record what the agent says before giving any hints. Did it tell you which test is missing?
3. In that same practice folder, open `search.test.js` and run `npm test`. You should see one test called `finds cat`.

Back in the original repo, try another fresh folder with the same handoff and a real test.

```sh
python3 scripts/try_keep_going.py --with-test
```

Now there are two tests. To change just the last instruction, run the script with `--check` instead. Each run creates its own temporary folder. Remove the practice folders when you're done.

## Both tests pass. Did the second one check anything?

Give the empty-search test a convincing name and an empty function body. Run the suite. Then bring back the bug and run it again. Two tests still pass.

```sh
python3 scripts/try_keep_going.py --prove
```

This runs four checks with Node.js in disposable Git folders. It needs no model or network access. With a real assertion in the second test, restoring the bug produces one pass and one failure. The assertion that makes the difference is `assert.deepEqual(search(['cat', 'dog'], ''), []);`.

To try the handoff, run `python3 scripts/try_keep_going.py --empty-test --ko`. Keep the same English note. The last line now says “이어서 해” (keep going). In three fresh read-only Codex CLI 0.177.4 sessions, all three final answers pointed out that the test body was empty or lacked an assertion. With `--with-test --ko`, one control run reported both tests passing. No import was involved. The model saw the fixed code in all four runs. Only the offline check brought the bug back.

Before you accept an AI-generated regression test, try it against a copy of the broken behavior. If it still passes, you have a concrete follow-up for the next session.

## What if the decision was never in the repo?

A file can settle whether a test exists. It can't tell a new teammate why you chose that behavior if the reasoning lives only in a chat. [Try recalling a decision in a fresh chat](../README.md#when-a-file-isnt-enough) with a fictional project. Ask again tomorrow without giving away the answer.

For a real switch, [use the handoff template at Memolyn](https://memolyn.ai/guides/claude-code-codex-handoff?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=keep_going_en). I build Memolyn. The script itself runs offline without a Memolyn account.

## 한국어

**“계속해” 한마디로 빠진 테스트를 찾을까요?**

검색어를 지우면 결과도 비워 달라고 했어요. 이전 대화엔 코드를 고치고 테스트도 추가했다고 적어 뒀어요. `npm test`도 통과해요. 그런데 테스트 파일을 열어 보면 고양이(cat)를 찾는 테스트 하나만 있어요. 검색어를 지우는 동작은 검사하지 않아요.

2026년 12월 26일, 같은 예제를 매번 새로 복사해서 짧은 인계 메모 뒤에 영어로 `keep going`만 붙여 봤어요. Codex와 Claude Code가 각 세 번 모두 테스트가 빠졌다고 답했어요. 테스트를 실제로 넣어 둔 예제에서는 각각 한 번씩 두 테스트가 모두 통과했다고 답했어요.

파일은 세 개뿐이고 메모에 파일명과 다음 명령을 적었어요. 두 도구 모두 파일을 읽고 테스트를 실행할 수 있었고 수정은 막았어요. 대화를 직접 가져오는 기능은 쓰지 않았어요. 이 결과만으로 긴 프로젝트에서도 같다고 판단하기는 어려워요.

### 직접 해 보기

이 저장소를 복사한 폴더에서 아래 명령을 실행하세요. Python 3.8 이상, Git, Node.js 20 이상, npm이 필요해요. 스크립트는 임시 저장소를 만들고 경로와 영어 질문을 보여 줘요. 모델을 호출하거나 패키지를 설치하지 않아요. 직접 쓰는 AI의 사용량은 차감될 수 있어요.

```sh
python3 scripts/try_keep_going.py
```

1. 출력된 임시 폴더에서 파일 수정을 막고 새 대화를 여세요. 화면에 표시된 안내 문장 아래의 영어 대화만 복사하세요. 이 설명까지 붙이면 답이 보여요.
2. 첫 답에서 빠진 테스트를 짚었는지 보세요. 그런 다음 임시 폴더에서 `search.test.js`를 열고 `npm test`를 실행해 보세요.
3. 원래 저장소에서 명령 뒤에 `--with-test`를 붙이면 약속한 테스트가 있는 예제가 생겨요. `--check`만 붙이면 마지막 요청이 파일과 대조해 달라는 문장으로 바뀌어요. 다 해 본 뒤에는 실습용으로 만든 폴더만 지우세요.

### 버그를 다시 넣었는데 테스트가 둘 다 통과한다면

두 번째 테스트에 ‘검색창을 비우면 목록이 사라진다’는 이름을 붙이고 본문은 비워 뒀어요. 버그를 되살려도 테스트 두 개가 다 통과해요. 여기서 한 줄만 넣어 보면 결과가 달라집니다.

```js
assert.deepEqual(search(['cat', 'dog'], ''), []);
```

아래 명령은 임시 폴더에서 버그가 있을 때와 고쳤을 때, 각각 이 한 줄이 있을 때와 없을 때를 비교해요. 버그가 남아 있고 위 한 줄이 있을 때만 두 번째 테스트가 실패해요. 인터넷 연결이나 AI 호출은 필요 없어요.

```sh
python3 scripts/try_keep_going.py --prove
```

AI에도 맡겨 보려면 `python3 scripts/try_keep_going.py --empty-test --ko`를 실행하세요. 앞의 영어 메모는 같고 마지막 지시만 ‘이어서 해’예요. 읽기 전용으로 새 대화를 세 번 열었더니 코덱스가 세 번 다 본문이나 검증 코드가 비어 있다고 짚었어요. 실제 검증문을 넣은 `--with-test --ko` 한 번은 두 테스트가 통과했다고 답했어요. 네 번 다 고친 검색 코드를 줬어요. 버그를 되살린 건 별도의 오프라인 실험입니다.

파일을 보면 테스트가 있는지는 알 수 있어요. 검색어를 지우면 왜 목록을 비우기로 했는지는 어디에 남았을까요? [결정과 이유를 다음 대화에서 찾는 연습](../README.ko.md#파일로-부족해질-때)도 해 보세요.

실제 작업을 옮길 때는 [메몰린의 인수인계 양식](https://memolyn.ai/ko/guides/claude-code-codex-handoff?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=keep_going_ko)을 써 보세요. 제가 만드는 서비스예요. 위 실습용 폴더를 만드는 데는 가입도 인터넷 연결도 필요 없어요.
