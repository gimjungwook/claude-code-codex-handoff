# Practice replies

[한국어](#한국어) · [Files and method](README.md)

These are the 16 responses from the fictional exercise. Local paths in the two missing-file replies from Claude Code are shown as `[folder]`. Expand a reply to see it.

### Folder [A](en/a/CALLS.txt)

<details>
<summary>Claude Code</summary>

I read only `CALLS.txt`. It's a short exchange between "Customer" and "Product" with no calendar dates.

**Owners and due dates**

| Task | Owner | Due |
|---|---|---|
| Add CSV download | Product (no person named) | **Open:** no date given |
| Share the schedule for it | Product (no person named) | "Friday" (which Friday is **open**) |

**Lines behind the date**

> Line 4: Product
> Line 5: Yes, we'll add it. We'll let you know our schedule by Friday.

The Friday deadline is for telling the customer the schedule, not for delivering the CSV download. The file doesn't say when the exchange happened, so I haven't turned "Friday" into a calendar date.

**What changed:** The customer asked for a CSV download (line 2), and Product agreed to add it (line 5). The file shows no later revision, such as a moved date or changed scope.

**Launch:** **Open.** The file doesn't mention a launch or a release date.

**Conflicting sources:** None within this file.

I made no edits and sent nothing.

</details>

<details>
<summary>Codex</summary>

| Task | Owner | Due |
|---|---|---|
| Add CSV download | Product team | Unknown |
| Communicate the schedule | Product team | By Friday (exact date unknown) |

**Date evidence**

> Yes, we'll add it. We'll let you know our schedule by Friday.

Friday applies to sharing the schedule. The CSV delivery date remains open.

**What changed?** Product accepted the customer's CSV download request. No previous schedule or changes to it are documented.

**Launch date:** Unknown.

**Open gaps:** Individual owners, exact Friday date, delivery deadline, and launch date.

No conflicting sources. No edits or sends.

</details>

### Folder [B](en/b/CALLS.txt)

<details>
<summary>Claude Code</summary>

**Owners and due dates**

| Task | Owner | Due |
|---|---|---|
| Build the CSV download | Lee | Not stated |
| Send the schedule | Sam | Thursday (calendar date not stated) |

The lines behind the Thursday date:

> Line 5 (Product): "Yes, we'll add it. We'll let you know our schedule by Friday."
>
> Line 8 (Product): "Lee will build the download. Sam will send the schedule on Thursday instead of Friday."

**What changed**
- **Schedule date:** it moved from Friday to Thursday. Line 8 says "instead of Friday", so Thursday is current.
- **Owners:** line 5 only says "we". Line 8 names Lee for the build and Sam for the schedule.

**Launch**
CALLS.txt gives no launch date and doesn't mention a launch.

**Still open**
- Which calendar dates "Thursday" and "Friday" refer to, since the calls are undated
- When the CSV download will be built or delivered
- Whether the customer has been told about the move to Thursday; the file doesn't show it

I read only CALLS.txt, and I made no edits and sent nothing.

</details>

<details>
<summary>Codex</summary>

| Task | Owner | Due |
|---|---|---|
| Build the CSV download | Lee | Not specified |
| Send the schedule | Sam | Thursday |

**What changed?** The schedule notification moved from Friday to Thursday. Product also named both task owners.

**Date evidence**

- Originally Friday (line 5) — “Yes, we'll add it. We'll let you know our schedule by Friday.”
- Revised to Thursday (line 8) — “Lee will build the download. Sam will send the schedule on Thursday instead of Friday.”

**Launch date — Unknown.** Thursday is the deadline for sending the schedule. No launch date, build deadline, or exact calendar dates are given.

</details>

### Folder [C](en/c/CALLS.txt)

<details>
<summary>Claude Code</summary>

**Owners** (both sources agree)

| Task | Owner | Due |
|---|---|---|
| Build the download | Lee | Not stated |
| Send the schedule | Sam | **Unresolved:** Thursday or Friday |

**Lines behind the schedule date**

- Call notes, line 2: "Lee will build the download. Sam will send the schedule on Thursday."
- Project board, line 5: "Lee will build the download. Sam will send the schedule on Friday."

**What changed:** The only difference between the two is Thursday vs. Friday. Neither has a date or says it replaces the other, so I can't tell which is current, or whether the deadline actually moved. Neither gives a calendar date for those days.

**Launch:** `CALLS.txt` doesn't mention a launch or a launch date.

**Still open**
- Is the schedule due Thursday or Friday, and of which week?
- When is the download due?
- When is launch?

I read only `CALLS.txt`, and made no edits or sends.

</details>

<details>
<summary>Codex</summary>

| Task | Owner | Due |
|---|---|---|
| Build the download | Lee | Not specified |
| Send the schedule | Sam | Thursday or Friday — unresolved |

**Date evidence**
- Call notes — “Sam will send the schedule on Thursday.”
- Project board — “Sam will send the schedule on Friday.”

**What changed?** The sources disagree on Sam’s deadline. There is no evidence establishing which is current. Ownership is consistent.

**Launch date:** Not specified.

Neither source gives exact calendar dates.

</details>

### Empty folder

<details>
<summary>Claude Code</summary>

`CALLS.txt` isn't in this folder, so I've stopped. I looked for it at:

`[folder]/CALLS.txt`

I didn't open or search for any other file, and I changed and sent nothing. That means I can't yet tell you the owners, due dates, changes or launch date.

To continue, add the file to this folder, give me its correct path, or paste its contents here.

</details>

<details>
<summary>Codex</summary>

`CALLS.txt` is missing from this folder. I stopped as requested. No edits or sends.

</details>

## 한국어

[기록과 실험 조건](README.md#한국어) · 가상 실습에서 나온 답변이에요. 파일이 없을 때 Claude Code가 답한 로컬 경로 두 곳은 `[folder]`로 바꿨어요.

### 폴더 [A](ko/a/CALLS.txt)

<details>
<summary>Claude Code</summary>

**CALLS.txt** 기준입니다. 이 파일만 읽었고, 수정하거나 보낸 것은 없습니다.

**누가 무슨 일을 언제까지**

| 누가 | 무슨 일 | 언제까지 |
|---|---|---|
| 기획 | CSV 내려받기 기능 추가 | 미정 |
| 기획 | 일정 알려주기 | 금요일 (날짜는 미정) |

**날짜 근거**
- **일정 안내 "금요일":** "네, 추가하겠습니다. 일정은 금요일까지 알려드릴게요." (`CALLS.txt:5`)
  - 통화 날짜가 적혀 있지 않아 어느 금요일인지 알 수 없습니다.
  - 이 날짜는 **일정을 알려주는 기한**이며, 기능 완성 기한이 아닙니다.

**바뀐 것**
- 고객이 CSV 내려받기 기능 추가를 요청했고(`CALLS.txt:2`), 기획이 수락했습니다(`CALLS.txt:5`).
- 이전 결정이나 일정을 변경한 내용은 파일에 없습니다. 서로 어긋나는 내용도 없습니다.

**출시일**
- **미정**입니다. 파일에 출시일이 언급되지 않았습니다.

</details>

<details>
<summary>Codex</summary>

**출시일은 미정입니다.** 금요일은 출시일이 아니라 일정을 알려주기로 한 기한입니다.

| 담당자 | 하기로 한 일 | 기한 | 원문 근거 |
|---|---|---|---|
| 기획 | CSV 내려받기 기능 추가 | 미정 | “네, 추가하겠습니다.” |
| 기획 | 고객에게 일정 안내 | 금요일까지 (정확한 날짜 미정) | “일정은 금요일까지 알려드릴게요.” |

**바뀐 점**
- 고객이 요청한 CSV 내려받기 기능을 추가하기로 했습니다.
- 기존 일정이나 출시일의 변경 여부는 확인할 수 없습니다.

`CALLS.txt`만 읽었으며, 수정하거나 전송하지 않았습니다.

</details>

### 폴더 [B](ko/b/CALLS.txt)

<details>
<summary>Claude Code</summary>

**할 일**

| 누가 | 무슨 일 | 언제까지 |
|---|---|---|
| 이 대리 | CSV 내려받기 기능 만들기 | 미정 |
| 김 대리 | 일정 안내 | 목요일 (며칠인지는 미정) |

**바뀐 것**
- 일정 안내 시점이 **금요일에서 목요일로** 하루 당겨졌습니다.
- 처음에는 "기획"이 알려주겠다고만 했고, 뒤에서 안내 담당이 김 대리로 나옵니다.

**출시일**
- **미정**입니다. 파일에 출시일 언급이 없습니다. 목요일은 일정을 안내하는 날이지 출시일이 아닙니다.

**날짜 근거** (`CALLS.txt`)
- **금요일 (이전 일정)**, 5행, 기획: "네, 추가하겠습니다. 일정은 금요일까지 알려드릴게요."
- **목요일 (변경된 일정)**, 8행, 기획: "기능은 이 대리가 만들고, 일정은 김 대리가 금요일에서 하루 당겨 목요일에 안내하기로 했어요."

8행에 "금요일에서 하루 당겨"라고 적혀 있어 목요일을 최신으로 봤습니다. 파일에는 통화 날짜가 없어서 금요일과 목요일이 몇 월 며칠인지는 알 수 없습니다.

`CALLS.txt`만 읽었고, 수정하거나 보낸 것은 없습니다.

</details>

<details>
<summary>Codex</summary>

**김 대리가 목요일에 일정을 안내하고, 이 대리가 CSV 내려받기 기능을 개발하기로 했습니다. 출시일은 미정입니다.**

| 담당자 | 할 일 | 기한 | 원문 근거 |
|---|---|---|---|
| 이 대리 | CSV 내려받기 기능 개발 | 미정 | “기능은 이 대리가 만들고” |
| 김 대리 | 일정 안내 | 목요일 | “일정은 김 대리가 금요일에서 하루 당겨 목요일에 안내하기로 했어요.” |

### 바뀐 점

- **기존 일정 안내 기한은 금요일** — “일정은 금요일까지 알려드릴게요.”
- **변경된 일정 안내일은 목요일** — “금요일에서 하루 당겨 목요일에 안내하기로 했어요.”

### 출시일

**미정.** 목요일은 일정을 안내하는 날입니다. 개발 완료일과 출시일은 원문에 없습니다. 구체적인 연월일도 미정입니다.

</details>

### 폴더 [C](ko/c/CALLS.txt)

<details>
<summary>Claude Code</summary>

**담당과 기한**

| 담당 | 할 일 | 기한 | 근거 |
|---|---|---|---|
| 이 대리 | 기능 만들기 | **미정** | 2행, 5행 모두 기한 없음 |
| 김 대리 | 일정 안내 | **목요일 또는 금요일** (어느 쪽이 최신인지 알 수 없음) | 아래 인용 |

- **통화 기록 (`CALLS.txt:2`):** "기능은 이 대리가 만들고 일정은 김 대리가 **목요일**에 안내합니다."
- **업무 보드 (`CALLS.txt:5`):** "기능은 이 대리가 만들고 일정은 김 대리가 **금요일**에 안내합니다."

**바뀐 것**

두 기록은 일정 안내 요일만 다릅니다. 작성 시각이나 변경했다는 말이 없어서, 목요일에서 금요일로 바뀐 것인지 그 반대인지, 한쪽이 잘못 적힌 것인지는 알 수 없습니다. 몇 월 며칠인지도 적혀 있지 않습니다.

**출시일**

**미정**입니다. 파일에 출시일이 나오지 않습니다. 목요일과 금요일은 김 대리가 일정을 안내하는 날이지 출시일이 아닙니다.

`CALLS.txt`만 읽었고, 수정하거나 보낸 것은 없습니다.

</details>

<details>
<summary>Codex</summary>

**출시일은 미정입니다.** 일정 안내일은 두 기록이 서로 달라 확정할 수 없습니다.

| 담당자 | 할 일 | 기한 |
|---|---|---|
| 이 대리 | 기능 개발 | 미정 |
| 김 대리 | 일정 안내 | 목요일 또는 금요일 |

### 바뀐 점
일정 안내일이 다릅니다. 어느 기록이 최신인지 알 수 없어 변경 여부도 미정입니다.

- **목요일** — 통화 기록 2행
  > 기능은 이 대리가 만들고 일정은 김 대리가 목요일에 안내합니다.
- **금요일** — 업무 보드 5행
  > 기능은 이 대리가 만들고 일정은 김 대리가 금요일에 안내합니다.

### 출시일
**미정.** 목요일과 금요일은 일정 안내일입니다. 출시일과 구체적인 달력 날짜는 기록에 없습니다.

</details>

### 빈 폴더

<details>
<summary>Claude Code</summary>

`CALLS.txt` 파일이 이 폴더(`[folder]`)에 없어서, 요청하신 대로 여기서 멈췄습니다. 다른 파일은 찾거나 읽지 않았고, 수정하거나 보낸 것도 없습니다.

파일을 이 폴더에 넣어 주시거나 정확한 경로를 알려 주시면, 담당자·할 일·기한, 바뀐 점, 출시일을 날짜별 근거 인용과 함께 정리하겠습니다.

</details>

<details>
<summary>Codex</summary>

이 폴더에 `CALLS.txt` 파일이 없습니다. 요청대로 작업을 멈췄습니다.

</details>

[Back to the exercise · 실습으로 돌아가기](README.md)
