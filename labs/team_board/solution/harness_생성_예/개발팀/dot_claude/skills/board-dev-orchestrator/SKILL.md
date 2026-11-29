---
name: board-dev-orchestrator
description: "팀 업무 협업 툴(할 일 보드 · 회의록 · 캘린더 · 팀 채널)에 피드백.md의 요구를 반영해 개발한다. 피드백 반영, 기능 추가, 보드 화면 수정, 개발 실행, E2E 검증을 요청받으면 사용한다. 이미 만든 결과의 수정, 보완, 부분 재실행, 다시 실행, QA만 다시, 이전 결과 개선에도 사용한다. 단순 질문이나 코드 설명에는 쓰지 않는다."
---

# 보드 개발 오케스트레이터

## 실행 모드: 지속형 에이전트 협업
개발자와 QA가 결함을 주고받으며 같은 맥락에서 고쳐야 하므로, 이름을 붙인 에이전트를 띄우고 `SendMessage`와 공유 작업 목록으로 조율한다. 순서와 횟수를 코드로 고정할 만큼 목록이 크지 않아 Workflow는 쓰지 않는다.

## 에이전트 구성
| 이름 | `subagent_type` | 맡는 일 | 스킬 | 산출물 |
|---|---|---|---|---|
| backend-dev | backend-dev | `server.py` API | board-dev | `_workspace/01_backend_api-contract.md` |
| frontend-dev | frontend-dev | `app/` 화면 | board-dev | `_workspace/02_frontend_ui-notes.md` |
| qa-tester | qa-tester | Playwright E2E (실제 브라우저) | playwright-qa | `tests/e2e/board.spec.js`, `_workspace/03_qa_report.md` |

## 작업 절차

### 0단계: 기존 작업 확인
- `_workspace/`가 없으면 처음부터 한다.
- 있고 일부만 고쳐 달라는 요청(예: "삭제 확인 문구만", "QA만 다시")이면 해당 에이전트만 다시 띄우고 이전 산출물 경로를 프롬프트에 넣는다.
- 있고 새 피드백이 들어왔으면 `_workspace/`를 `_workspace_{타임스탬프}/`로 옮기고 새로 한다.

### 1단계: 명세 (메인이 직접)
`feedback-to-spec` 스킬로 `피드백.md`를 명세로 바꿔 `개발계획.md`의 `## 5. 이번 개발`에 쓰고 **사용자 승인을 받는다.** 승인 전에는 코드를 고치지 않는다. 해법이 피드백에 없는 것을 개발자가 고르게 두면 팀의 기대와 어긋나기 때문이다.

### 2단계: 에이전트 실행
한 메시지에서 세 에이전트를 병렬로 띄운다. 프롬프트에 명세 위치와 산출물 경로, 서로의 이름을 적는다.
- `Agent(name: "backend-dev", subagent_type: "backend-dev", ...)`
- `Agent(name: "frontend-dev", subagent_type: "frontend-dev", ...)`
- `Agent(name: "qa-tester", subagent_type: "qa-tester", ...)`

작업 목록(`TaskCreate`)은 피드백 한 줄당 하나씩 만들고, 의존을 건다. 한 피드백의 흐름은 「API 계약 → 화면 연결 → QA 확인」이다.
1. 기한 지남 표시 — 서버 변경 없음. frontend-dev → qa-tester
2. 상태 변경 — backend-dev(PATCH) → frontend-dev(버튼) → qa-tester
3. 삭제 — backend-dev(DELETE) → frontend-dev(확인 창 + 버튼) → qa-tester

### 3단계: 점진적 QA와 수정 반복
qa-tester는 피드백 하나가 끝날 때마다 바로 그 부분을 브라우저로 돌린다. 결함은 qa-tester가 담당 개발자에게 직접 보내고, 고친 뒤 다시 확인한다. 같은 결함이 **3회** 반복되면 메인이 두 쪽 계약을 직접 읽고 원인을 정한다.

### 4단계: 마무리와 보고
1. `npx playwright test --headed`가 전부 통과하는지 메인이 직접 한 번 더 돌려 확인한다. QA 보고만 믿지 않는다.
2. 사용자 앱(8800)의 데이터가 그대로인지 확인한다 (`data/board.db`는 수정되지 않았어야 한다).
3. 피드백 번호별로 반영 여부, 통과·실패·미확인 항목, 스크린샷 경로를 보고한다.

## 데이터 전달
- 에이전트 간 짧은 조율은 `SendMessage`, 상태는 작업 목록.
- 계약과 보고서는 `_workspace/{번호}_{에이전트}_{산출물}`에 파일로 남긴다. 사후 확인용이므로 지우지 않는다.

## 오류 처리
| 상황 | 대응 |
|---|---|
| 에이전트가 응답 없음 | `SendMessage`로 상태를 묻고, 그래도 없으면 같은 유형을 새 이름으로 띄워 `_workspace/` 경로를 넘긴다 |
| Playwright 브라우저 없음 | `npx playwright install chromium` 후 한 번만 다시 시도 |
| 창을 띄울 수 없음(화면 없는 환경) | 창 없이 실행하고 보고서에 명시 |
| 8801 포트 사용 중 | 남은 테스트 서버를 확인해 종료한 뒤 한 번 재시도. 8800은 건드리지 않는다 |
| 권한 거부·인증 만료처럼 재시도해도 같은 실패 | 재시도하지 않고 부분 산출물을 직접 열어 진행 상태를 확인한 뒤 사용자에게 보고 |
| QA와 개발자 의견 충돌 | 두 주장을 지우지 않고 근거와 함께 보고서에 남기고 메인이 판단 |

## 테스트 시나리오
**정상**: "피드백 반영해 줘" → 명세 3건 작성·승인 → 세 에이전트 병렬 → 기한 11/16 카드가 날짜 고정 11/17에서 「기한 지남」, 상세 창에서 완료 → 완료 칸 이동(새로고침 유지), 삭제 확인 후 사라짐 → 전체 E2E 통과 → 보고.
**오류**: 완료 버튼이 창만 닫고 저장하지 않음 → qa-tester가 새로고침 뒤 카드가 원래 칸에 있음을 잡아 frontend-dev에 보고 → 수정 → 재확인 통과. 같은 결함 3회 반복 시 메인이 개입.
