# MCP 도구 — team-board · 채운 예 (solution/mcp_server.py)

## 읽기
| 질문 | 도구 | 받는 값 |
|---|---|---|
| 이준호 할 일 보여 줘 | list_tasks | owner · status |
| 3번 할 일 자세히 | get_task | id |
| 기한 지난 것 있어? | overdue_tasks | today |
| 회의록 뭐 있어? | list_meetings | 없음 |
| 11/3 회의록 보여 줘 | get_meeting | id |
| 11/17 일정 보여 줘 | list_events | from · to |
| 11/12 채널 메시지 | list_messages | date |

## 쓰기
| 하는 일 | 도구 | 받는 값 |
|---|---|---|
| 할 일 추가 | add_task | title · owner · due · source |
| 상태 바꾸기 | update_task_status | id · status |

## 위험한 쓰기 — 5장 Hook
| 하는 일 | 도구 | 왜 위험한가 |
|---|---|---|
| 할 일 지우기 | delete_task | 되돌릴 수 없음 |
| 회의록 고치기 | update_meeting | 원본 기록이 바뀜 |
