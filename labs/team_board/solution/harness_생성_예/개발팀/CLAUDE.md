# 팀 업무 협업 툴

파이썬 표준 라이브러리 + SQLite 서버(`server.py`)와 바닐라 JS 화면(`app/`). 실행은 `python3 server.py` → http://127.0.0.1:8800. 실제 데이터는 `data/board.db`, 테스트는 8801 · `data/test.db`.

## 하네스: 보드 개발팀

**목표:** `피드백.md`의 요구를 명세 → 구현 → Playwright 브라우저 QA 순서로 반영한다.

**호출 조건:** 피드백 반영, 기능 추가, 보드 화면 수정, 개발 실행, E2E 검증을 요청받으면 `board-dev-orchestrator` 스킬을 사용한다. 후속 수정·부분 재실행에도 사용한다. 단순 질문에는 직접 답해도 된다.

**변경 이력:**
| 날짜 | 변경 내용 | 대상 | 사유 |
|---|---|---|---|
| 2026-11-30 | 처음 구성 (backend-dev · frontend-dev · qa-tester, 스킬 4개) | 전체 | 피드백.md 3건 반영, QA는 Playwright로 브라우저 확인 |
