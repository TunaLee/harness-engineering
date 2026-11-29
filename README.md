# 하네스 엔지니어링 · 내 업무 에이전트

Claude Code(CLAUDE.md · Skills · Hooks · 권한 설정 · 서브에이전트)와 MCP(노션 · 슬랙 · 구글 드라이브)로
**믿고 맡길 수 있는 업무 에이전트**를 만드는 강의 슬라이드와 실습 자료.

- 슬라이드: https://tunalee.github.io/harness-engineering/ (← → 이동 · PDF 버튼)
- 다시 만들기: `python3 src/build.py` → `docs/index.html`

## 구성 — 개념마다 「설명 → 바로 그 실습」

| 장 | 주제 | 실습 (`labs/team_board`) |
|---|---|---|
| 1 | 하네스 엔지니어링 — LLM · 도구 → 프롬프트 → 컨텍스트 → 에이전트 → 하네스 · 멀티에이전트 | |
| 2 | .claude 폴더 — 구조 · 위치 · 로드 시점 · CLAUDE.md | |
| 3 | MCP 연결 | 3-1 · MCP 로 협업 툴 DB 보기 · MCP 서버 테스트 · 3-2 · 공개 MCP(Microsoft Learn) |
| 4 | Skill | 4-1 · 반복 업무(회의록 → 할 일) → Skill · 4-2 · 내 반복 업무 → Skill |
| 5 | 통제 · Hook | 5-1 · DB 쓰기 막기 → Hook · 5-2 · 내 규칙 → Hook |
| 6 | Sub Agent · 검증 | 6-1 · 회의록 셋을 동시에 → Sub Agent · 6-2 · 내 업무 → Sub Agent |
| 7 | 개발 오케스트레이션 | 7 · 기획자 · 리더 · 개발자 Agent + dev-flow Skill → 팀장 요청 개발 · E2E 검토 |
| 8 | 업무 분석 · 내 업무 하네스 | 8 · 회의록 정리 에이전트 설계서 |
| 9 | 오픈소스 하네스 — 개발 하네스 · 플러그인 · Superpowers · gstack · 설치 전 점검 | |
| 10 | 하네스 키우기 — 수정 요청 → 하네스 한 줄 · 마무리 | |

## 실습 (`labs/`)

| 폴더 | 내용 |
|---|---|
| `team_board/` | 모든 실습 · 업무 협업 툴(할 일 · 회의록 · 캘린더 · 채널 · SQLite) · MCP 서버 · MCP 테스트 · E2E · 강사용 완성본(`solution/` · Skill · Hook · Agent 예시 답) |

수강생용 묶음: `docs/dl/team_board.zip` 하나 (solution 제외).

## 출처

- 장 · 그림 · 실습: [posco-dx](https://github.com/TunaLee/posco-dx) 하네스 엔지니어링 강의 (`src/hx.py` 장을 `v3kit.pick` 으로 꺼내 씀)
- LLM · 도구가 필요한 이유: 평택대 교안 (`src/ptu.py`)

모든 사람 · 회사 · 데이터 예시는 교육용 가상 자료다.
