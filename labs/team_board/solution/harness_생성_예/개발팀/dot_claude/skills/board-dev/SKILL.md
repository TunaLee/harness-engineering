---
name: board-dev
description: "팀 업무 협업 툴(server.py · store.py · app/)을 고칠 때 지킬 공통 규칙. backend-dev, frontend-dev가 코드를 수정하기 전에 사용한다. 프로젝트 구조, 건드리면 안 되는 파일, 테스트용 서버 띄우는 법을 담는다."
---

# 보드 개발 공통 규칙

## 구조
| 파일 | 역할 |
|---|---|
| `server.py` | 화면 제공 + `/api/...` + SQLite. 파이썬 표준 라이브러리만 쓴다 |
| `store.py` | DB 열기. `rows(sql, args)`로 읽는다 |
| `app/app.js` | 할 일 보드(`render`, `late`, `openDetail`). 상태는 `STEPS = 할 일/진행 중/완료` |
| `app/views.js` | 회의록·캘린더·채널 읽기 화면 |
| `tests/e2e/` | Playwright 테스트 |

## 규칙과 이유
- **의존성을 늘리지 않는다.** 실습 환경은 파이썬 설치만 전제하고, 서버는 `python3 server.py` 한 줄로 켜져야 한다.
- **`seed.py`, `mcp_server.py`, 회의록·일정·채널 데이터는 고치지 않는다.** 이번 피드백과 무관하고, 회의록 원본 보존이 과제의 일부다. 고칠 일이 생기면 리더에게 먼저 묻는다.
- **상태 값은 `STEPS`의 세 가지뿐이다.** 서버도 같은 값만 받는다. 어긋나면 카드가 어느 칸에도 안 보인다.
- **실제 DB `data/board.db`는 쓰지 않는다.** 확인용 서버는 `BOARD_DB=data/test.db BOARD_PORT=8801 python3 server.py`로 띄운다. 사용자가 8800에 켜 둔 앱과 데이터를 지키기 위해서다.
- 화면 문구는 한국어. 기존 파일의 들여쓰기와 따옴표 스타일을 따른다.
- 변경은 명세에 있는 것만 한다. 주변 정리는 하지 않는다.
