# 하네스 엔지니어링 · 내 업무 에이전트

Claude Code(CLAUDE.md · Skills · Hooks · 권한 설정 · 서브에이전트)와 MCP(노션 · 슬랙 · 구글 드라이브)로
**믿고 맡길 수 있는 업무 에이전트**를 만드는 강의 슬라이드와 실습 자료.

- 슬라이드: https://tunalee.github.io/harness-engineering/ (← → 이동 · PDF 버튼)
- 다시 만들기: `python3 src/build.py` → `docs/index.html`

## 구성

| 장 | 주제 | 실습 |
|---|---|---|
| 1 | 하네스 엔지니어링 — LLM · 도구 → 프롬프트 → 컨텍스트 → 에이전트 → 하네스 · 멀티에이전트 · 같은 모델 다른 하네스 | |
| 2 | .claude 폴더 — 구조 · 위치 · 로드 시점 · CLAUDE.md · Skill · Hook · Sub Agent | |
| 3 | 직접 만들기 — 빈 기능 개발 → E2E 테스트 → 테스트 Skill → 고칠 때마다 E2E Hook → 검토 Agent | `team_board` |
| 4 | 업무 분석 · 에이전트 설계 | `meeting_agent` |
| 5 | MCP 연결 — 노션 · 슬랙 · 드라이브 · 필요한 도구만 | `meeting_agent` |
| 6 | 내 업무 Skill — CLAUDE.md · 회의록 Skill | `meeting_agent` · `my_skill` |
| 7 | 통제 · 안전장치 — 권한 · Hook · 가드레일 | `meeting_agent` · `team_board` |
| 8 | 검증 루프 — 검증 기준 · 검토 Sub Agent | `meeting_agent` · `team_board` |
| 9 | 운영하며 키우기 — 슬랙 공유 · 하네스 갱신 | |

## 실습 (`labs/`)

| 폴더 | 내용 |
|---|---|
| `team_board/` | 1 ~ 3장 · 업무 협업 툴(할 일 · 회의록 · 캘린더 · 채널 · SQLite) · MCP 서버 · MCP 테스트 · E2E · 강사용 완성본 |
| `meeting_agent/` | 공통 실습 · 회의록 정리 에이전트 · 원본 회의록 3개 · 강사용 완성본(`solution/`) |
| `my_skill/` | 5장 「내 업무 Skill」 · 업무 도구별 여섯 가지 (주간 보고 · 슬랙 요약 · 메일 정리 · 회의 준비 · 문서 비교 · 규정 문의) · 폴더마다 함정 · 강사용 정답 |

수강생용 묶음: `docs/dl/team_board.zip` · `docs/dl/meeting_agent.zip` · `docs/dl/my_skill.zip` (solution 제외).

## 출처

- 장 · 그림 · 실습: [posco-dx](https://github.com/TunaLee/posco-dx) 하네스 엔지니어링 강의 (`src/hx.py` 장을 `v3kit.pick` 으로 꺼내 씀)
- LLM · 도구가 필요한 이유: 평택대 교안 (`src/ptu.py`)

모든 사람 · 회사 · 데이터 예시는 교육용 가상 자료다.
