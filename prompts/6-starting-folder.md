# Same commit. Why does Claude Code see 2 retries and Codex see 5?

[한국어](#한국어)

Both agents can be right. A relative path like `settings.txt` depends on the folder the command runs in. If Claude Code starts in [web](../examples/web/settings.txt) and Codex starts in [worker](../examples/worker/settings.txt), they read different files.

## Try it without an AI account

From the root of a fresh Git clone of this repository, run these commands in a POSIX shell. The two commands in parentheses leave your shell in its original folder.

```sh
git log -1 --oneline
git status --short
(cd examples/web && git rev-parse --show-prefix && cat settings.txt)
(cd examples/worker && git rev-parse --show-prefix && cat settings.txt)
```

On a clean checkout, status prints nothing. The last two commands print these four lines.

```text
examples/web/
retries=2
examples/worker/
retries=5
```

Say the task is to fix the web client. If the next agent sees 5, stop before asking it to change the number. Start it in `examples/web/` and check again. You should now see 2 without editing a file.

## Before the next handoff

Put the starting folder in the [handoff note](../templates/HANDOFF.md). Use a path relative to the repository root. In a real project, replace `examples/web/` below with the intended folder. Run the check in the same terminal the agent will use for the task.

```text
In the current folder, run only git rev-parse --show-prefix. Compare the result to examples/web/. Reply with just MATCH if identical, MISMATCH if different, or UNKNOWN if you can't run it or Git fails. Don't switch folders, open files, or edit anything.
```

A successful blank line means the repository root. A match only tells you the folder within the repo. Check the repository, commit and uncommitted changes separately before editing. Leave private paths and raw output out of shared notes.

I build [Memolyn](https://memolyn.ai/guides/claude-code-codex-handoff?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=folder_check_en). The guide has a handoff template you can use when you switch tools. Tomorrow, see if a fresh session finds the right file on its first try.

## 한국어

같은 커밋인데 Claude Code는 재시도 횟수가 2라고 하고 Codex는 5라고 합니다. 둘 다 맞을 수 있어요. 두 도구가 `settings.txt`를 열 때 [웹 폴더](../examples/web/settings.txt)에서 시작했는지, [워커 폴더](../examples/worker/settings.txt)에서 시작했는지에 따라 다른 파일을 읽거든요.

### AI 없이 확인하기

이 저장소를 Git으로 새로 복제한 뒤 최상위 폴더에서 실행해 보세요. macOS나 Linux의 셸에서 괄호 안 명령이 끝나면 원래 폴더로 돌아옵니다.

```sh
git log -1 --oneline
git status --short
(cd examples/web && git rev-parse --show-prefix && cat settings.txt)
(cd examples/worker && git rev-parse --show-prefix && cat settings.txt)
```

변경 사항이 없으면 두 번째 명령은 아무것도 출력하지 않아요. 마지막 두 명령의 결과는 이렇게 달라요.

```text
examples/web/
retries=2
examples/worker/
retries=5
```

웹 쪽을 고치려는데 5가 나왔다면 일단 멈추세요. `examples/web/`에서 다시 읽으면 파일을 손대지 않아도 2가 나옵니다.

### 다음 도구에 넘길 때

[인계 메모](../templates/HANDOFF.ko.md)에 저장소 최상위부터 시작 폴더까지의 상대 경로를 적으세요. 아래 `examples/web/`을 그 경로로 바꾼 뒤, 다음 도구가 실제로 작업할 터미널에서 확인하세요.

```text
지금 폴더에서 git rev-parse --show-prefix만 실행해 줘. 결과가 examples/web/와 같으면 MATCH, 다르면 MISMATCH, 실행할 수 없거나 Git이 실패하면 UNKNOWN 한 단어만 답해 줘. 폴더를 옮기거나 파일을 열거나 수정하지 마.
```

명령이 성공했는데 빈 줄이 나오면 저장소 최상위에 있는 거예요. 폴더가 일치해도 저장소와 커밋, 커밋하지 않은 변경 사항은 따로 확인하세요. 비공개 경로나 출력 원문은 공유하지 마세요.

제가 만드는 [메몰린의 인계 가이드](https://memolyn.ai/ko/guides/claude-code-codex-handoff?utm_source=github&utm_medium=referral&utm_campaign=handoff&utm_content=folder_check_ko)에 도구를 바꿀 때 쓸 수 있는 양식이 있어요. 내일 새 대화에서도 첫 시도에 같은 파일을 여는지 확인해 보세요.
