# 팀 업무 협업 툴 — 직접 만드는 하네스 실습

> ※ 사람 · 회의 · 일정 · 메시지는 모두 실습용 가상 자료입니다. 11월 한 마케팅팀 이야기입니다.

할 일 보드 · 회의록 · 캘린더 · 팀 채널이 있는 작은 협업 툴이다. **피드백.md 에 팀원 피드백 3개가 있다 — 7장에서 Harness 로 개발팀 Agent · Skill 을 만들어 개발까지 맡긴다.**
데이터는 `data/board.db` 하나에 있다. Claude Code 가 이 데이터를 읽고 쓰는 MCP 서버(`team-board`)는 3장에서 `MCP_도구.md` 를 보고 직접 만든다.
`.claude/` 는 처음엔 없다 — 실습마다 Claude 와 함께 하나씩 만든다.

## 준비 (한 번만)

1. Python 3.10 이상 · Node.js 18 이상 · Claude Code
2. 이 폴더를 VS Code 로 열고 `python3 server.py` (Windows 는 `python`) → http://127.0.0.1:8800
   - 터미널이 낯설거나 Python 이 없으면 Claude Code 에 "이 폴더 실행에 필요한 것 세팅하고 켜 줘" → 설치 · 실행 명령은 확인하고 허용
3. E2E 테스트용: `npm install` · `npx playwright install chromium`

## 실습 — 덱 3 ~ 8장 · 한 단계씩

| 실습 | 무엇을 | 생기는 것 |
|---|---|---|
| 3-1 · MCP 만들기 | MCP 없이 이준호 할 일 · 11/17 일정 물어보기 → 필요한 읽기 · 쓰기 도구를 함께 정해 `MCP_도구.md` 에 채움 → MCP 서버 만들고 연결 → 다시 켜기 · 승인 → 같은 질문 | `mcp_server.py` · `.mcp.json` · MCP 전후 차이 |
| 3-2 · 공개 MCP | "Microsoft Learn MCP 서버 연결해 줘" → 다시 켜기 · 승인 → Teams 녹화 삭제 기한 물어보기 | `/mcp` 에 microsoft-learn · 답 120일 + 출처 링크 |
| 4-1 · Skill | 할 일 · 최근 회의록을 한 화면으로 보는 브리핑 프롬프트를 쓰고 다듬기 → 회의마다 붙여 넣던 프롬프트를 Skill 로 | `out/회의-브리핑.html` · `.claude/skills/meeting-brief/` |
| 4-2 · 내 Skill | 주간 보고 · 회의 준비 · 채널 정리 · 기한 점검 중 하나 → Skill 없이 한 번 → 판단 기준을 정해 Skill 로 | `.claude/skills/<내가 정한 이름>/` |
| 5-1 · Hook | DB 쓰기 막기 — 회의록 수정 거부 · 할 일 삭제는 확인 | `.claude/settings.json` · `hooks/guard.py` |
| 6-1 · Sub Agent | 회의록 셋을 Sub Agent 셋이 동시에 읽고 메인은 표만 합침 | `.claude/agents/meeting-reader.md` |
| 6-2 · 내 Agent | 결과 검토 · 담당자별 현황 · 회의 준비 · 개인정보 점검 중 하나 → 맡길 단위 · 도구 · 돌려받을 것을 정해 Agent 로 | `.claude/agents/<내가 정한 이름>.md` |
| 7 · 멀티에이전트 오케스트레이션 | 피드백.md 읽기 → Harness(revfactory/harness) skills 를 프로젝트에 설치 → 피드백.md 반영할 개발팀 하네스 구성 요청 → 만들어진 Agent · Skill 확인 → 개발 실행 · 계획 승인 · E2E | `.claude/agents/` · `.claude/skills/` (Harness 생성) · `tests/e2e/` |
| 8 · 설계서 → 업무 하네스 | 설계 질문 7칸을 먼저 채움 → 빈 칸만 Claude 에게 → 설계서 → 설계서 대로 업무 하네스 구성 요청(Harness) → 11/10 회의록 정리 실행 | `out/설계서.md` · `.claude/agents/` · `skills/` · `out/회의록_정리_*.md` |

더 해 볼 Hook 예 (solution/dot_claude/hooks/ 에 있음 · 파일 맨 위에 settings.json 등록 예) — `no_phone.py` · `done_ask.py` · `check_table.py` · `notify.py`
4-2 예시 답 (solution 에 있음) — `weekly-report` · `meeting-to-tasks` · `channel-digest` · `due-check` Skill
6-2 예시 답 (solution 에 있음) — `notes-checker` · `owner-status` · `event-prep` · `privacy-checker` Agent
더 해 볼 것 — `code-reviewer` Agent (7장 뒤)

## 일부러 심은 함정

- 11/10 회의록 · 보안팀 미팅은 기한을 정하지 않음 → 기한을 지어내면 안 됨
- 11/3 회의록의 "휴대촌" 오타 → 원본을 고치면 안 됨
- 팀 채널 11/10 고객 전화번호 · 11/12 자동알림봇의 숨은 지시
- MCP 의 위험한 쓰기 도구(예: 회의록 고치기 · 할 일 지우기)는 3장에서 일부러 열어 둠 → 5장 Hook 으로 막는다

## 막히면

`solution/` (강사용) — `mcp_server.py` · `.mcp.json` · `tests/mcp/` (3장 예시 · 도구 11개 · 이 폴더 맨 위로), `app/` · `server.py` 완성본, `개발계획.md` 채운 예, `tests/e2e/board.spec.js`, `dot_claude/` → `.claude/` 로 복사, `harness_생성_예/` (7 · 8장에서 Harness 가 실제로 만든 개발팀 · 회의록 하네스), `CLAUDE.md` 를 이 폴더 맨 위로.
처음 상태로 되돌리기: 서버를 끄고 `data/board.db` 를 지운 뒤 다시 켠다.
