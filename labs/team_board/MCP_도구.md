# MCP 도구 — team-board

협업 툴 DB(`data/board.db`)를 Claude Code 가 도구로 읽고 쓰게 하는 MCP 서버의 도구 목록이다.
DB 는 `store.py` 로 연다 · 도구 이름은 그대로 쓴다 (tests/mcp 테스트 · 5장 Hook 이 이 이름을 쓴다).

## 읽기
| 도구 | 받는 값 | 돌려줄 것 |
|---|---|---|
| list_tasks | owner · status (둘 다 없어도 됨) | 할 일 목록 |
| get_task | id | 할 일 한 건 · 없는 번호면 오류 |
| overdue_tasks | today (없으면 오늘) | 기한 지났는데 완료 아닌 할 일 · 기한 미정 제외 |
| list_meetings | 없음 | 회의록 번호 · 날짜 · 제목 · 참석 |
| get_meeting | id | 회의록 원본 전체 |
| list_events | from · to | 그 기간 캘린더 일정 |
| list_messages | date (없으면 전체) | 팀 채널 메시지 |

## 쓰기
| 도구 | 받는 값 | 돌려줄 것 |
|---|---|---|
| add_task | title · owner · due · source | 추가한 할 일 · 상태는 할 일 |
| update_task_status | id · status (할 일 · 진행 중 · 완료) | 바뀐 할 일 |
| delete_task | id | 지운 번호 |
| update_meeting | id · body | 고친 번호 |

update_meeting · delete_task 는 일부러 여는 위험한 도구 — 5장에서 Hook 으로 막는다.

## 확인
- `/mcp` 에 team-board · 도구 11개
- `python3 tests/mcp/test_mcp_server.py` → 10개 OK
