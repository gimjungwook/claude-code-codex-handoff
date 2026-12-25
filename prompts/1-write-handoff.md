# 1. Ask the agent you're leaving for a handoff

Send this before you switch, while the old agent still has the conversation.

```text
I'm moving this project to [Codex / Claude Code]. Write HANDOFF.md with only what a new agent can't learn from the code. Use this session, your memory of this project, AGENTS.md or CLAUDE.md, and the recent commits.

Start with up to 10 decisions, each with the reason and the date if you can find it. Count something as decided only if I agreed to it. Then list what we tried and dropped, with why it failed. Then list what's unfinished, with the next command or test to run. Keep ideas we never settled in their own list.

If a command depends on where it runs, include the starting folder relative to the repository root if safe to share. Otherwise mark it for local verification. Mark anything you're guessing. Leave out passwords, keys and personal details. Don't change any other file.
```

## 한국어

```text
이 프로젝트를 [Codex / Claude Code]로 옮길 거야. 새 에이전트가 코드만 보고는 알 수 없는 것만 담아 HANDOFF.md를 써 줘. 이번 대화, 네가 기억하는 이 프로젝트 내용, AGENTS.md나 CLAUDE.md, 최근 커밋을 참고해.

먼저 결정한 것을 10개까지 이유와 함께 적고, 날짜를 찾을 수 있으면 날짜도 적어 줘. 내가 동의한 것만 결정으로 쳐. 그다음 해 봤다가 그만둔 것과 실패한 이유를 적어 줘. 그다음 아직 끝나지 않은 일과 다음에 돌릴 명령이나 시험을 적어 줘. 결론이 안 난 의견은 따로 모아 줘.

명령을 어느 폴더에서 실행했는지가 중요하면 공유해도 되는 상대 경로만 적어 줘. 비공개 경로라면 직접 확인할 항목이라고 표시해 줘. 짐작한 것은 짐작이라고 표시해. 비밀번호, 키, 개인정보는 빼고, 다른 파일은 바꾸지 마.
```
