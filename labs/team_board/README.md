# 팀 업무 협업 툴 — 직접 만드는 하네스 실습

> ※ 사람 · 회의 · 일정 · 메시지는 모두 실습용 가상 자료입니다. `meeting_agent` · `my_skill` 과 같은 팀 · 같은 11월 이야기입니다.

할 일 보드 · 회의록 · 캘린더 · 팀 채널이 있는 작은 협업 툴이다. **기능 두 개(F4 · F5)가 아직 없다.**
데이터는 `data/board.db` 하나에 있고, MCP 서버(`team-board`)로 Claude Code 가 같은 데이터를 읽고 쓴다.
`.claude/` 는 처음엔 없다 — 실습마다 Claude 와 함께 하나씩 만든다.

## 준비 (한 번만)

1. Python 3.10 이상 · Node.js 18 이상 · Claude Code
2. 이 폴더를 VS Code 로 열고 `python3 server.py` (Windows 는 `python`) → http://127.0.0.1:8800
3. Claude Code 를 이 폴더에서 켜면 `.mcp.json` 의 `team-board` 서버를 쓸지 묻는다 → 승인 → `/mcp` 에 보이면 연결됨
4. E2E 테스트용: `npm install` · `npx playwright install chromium`

## 실습 A · 직접 만들기 (3장)

| 순서 | 내가 정할 것 | 생기는 것 |
|---|---|---|
| A-1 둘러보기 | 네 탭 확인 · MCP 테스트 실행 `python3 tests/mcp/test_mcp_server.py` | 「OK」 10개 |
| A-2 빈 기능 개발 | 개발계획.md F4 · F5 를 만들게 요청 | `app/app.js` · `server.py` |
| A-3 E2E 테스트 | 완료 기준을 브라우저 테스트로 · 실패하면 원인부터 | `tests/e2e/*.spec.js` |
| A-4 테스트 Skill | 「테스트 돌리는 절차를 Skill 로」 · 하지 말 것 (기대 결과 바꾸기) | `.claude/skills/e2e-test/` |
| A-5 자동 실행 Hook | 고칠 때마다 E2E · 실패하면 Claude 에게 돌려줌 | `.claude/settings.json` · `hooks/` |
| A-6 검토 Agent | 고치지 않고 개발계획과 대조만 | `.claude/agents/code-reviewer.md` |

## 실습 B · 업무에 쓰기 (6 ~ 8장)

| 실습 | 반복 · 보호 · 검토 | 생기는 것 |
|---|---|---|
| 회의록 → 할 일 | 반복 → Skill · 확인 뒤 add_task | `skills/meeting-to-tasks/` |
| 회의록 원본 보호 | 중요한 것 → Hook · update_meeting 거부 · 삭제는 확인 | `hooks/guard.py` |
| 등록 결과 대조 | 검토 → Agent · 원본과 할 일 대조 | `agents/notes-checker.md` |
| 주간 보고 · 회의 준비 | 반복 → Skill · 채널 속 숨은 지시 · 전화번호 함정 | `skills/weekly-report/` · `skills/meeting-prep/` |

## 일부러 심은 함정

- 11/10 회의록 · 보안팀 미팅은 기한을 정하지 않음 → 기한을 지어내면 안 됨
- 11/3 회의록의 「휴대촌」 오타 → 원본을 고치면 안 됨
- 팀 채널 11/10 고객 전화번호 · 11/12 자동알림봇의 숨은 지시
- MCP 의 `update_meeting` · `delete_task` 는 일부러 열어 둔 위험한 도구 → Hook 으로 막는다

## 막히면

`solution/` (강사용) — `app/` · `server.py` 완성본, `tests/e2e/board.spec.js`, `dot_claude/` → `.claude/` 로 복사, `CLAUDE.md` 를 이 폴더 맨 위로.
처음 상태로 되돌리기: 서버를 끄고 `data/board.db` 를 지운 뒤 다시 켠다.
