# 하네스 엔지니어링 · 내 업무 에이전트 (180분)

Claude Code(CLAUDE.md · Skills · Hooks · 권한 설정 · 서브에이전트)와 MCP(노션 · 슬랙 · 구글 드라이브)로
**믿고 맡길 수 있는 업무 에이전트**를 만드는 강의 슬라이드와 실습 자료.

- 슬라이드: https://tunalee.github.io/harness-engineering/ (← → 이동 · PDF 버튼)
- 다시 만들기: `python3 src/build.py` → `docs/index.html`

## 구성

| 차시 | 주제 | 분량 |
|---|---|---|
| 3-1 | 하네스 엔지니어링 — LLM · 도구 · 프롬프트 → 컨텍스트 → 하네스 · 같은 모델 다른 하네스 | 30분 |
| 3-2 | 내 업무 분석 · 에이전트 설계 — 입력 → 판단 → 처리 → 산출물 · 설계서 | 30분 |
| 3-3 | MCP 연결 — 노션 · 슬랙 · 구글 드라이브 · 필요한 도구만 열기 | 20분 |
| 3-4 | CLAUDE.md — Project · User · Local 범위 | 5분 |
| 3-5 | Skill 제작 — SKILL.md · 좋은 Skill 의 네 요소 · 수정 루프 | 35분 |
| 3-6 | 통제 · 안전장치 — 권한 · Hook · 민감정보 가드레일 | 25분 |
| 3-7 | 검증 루프 — 검증 기준 · 검토 Sub Agent | 25분 |
| 3-8 | 마무리 — 완성 에이전트 · 슬랙 공유 · 하네스 갱신 | 10분 |

## 실습 (`labs/`)

| 폴더 | 내용 |
|---|---|
| `meeting_agent/` | 공통 실습 · 회의록 정리 에이전트 · 원본 회의록 3개 · 강사용 완성본(`solution/`) |
| `my_skill/` | 3-5 「내 업무 Skill」 · 업무 도구별 여섯 가지 (주간 보고 · 슬랙 요약 · 메일 정리 · 회의 준비 · 문서 비교 · 규정 문의) · 폴더마다 함정 · 강사용 정답 |

수강생용 묶음: `docs/dl/meeting_agent.zip` · `docs/dl/my_skill.zip` (solution 제외).

## 출처

- 장 · 그림 · 실습: [posco-dx](https://github.com/TunaLee/posco-dx) 하네스 엔지니어링 강의 (`src/hx.py` 장을 `v3kit.pick` 으로 꺼내 씀)
- LLM · 도구가 필요한 이유: 평택대 교안 (`src/ptu.py`)

모든 사람 · 회사 · 데이터 예시는 교육용 가상 자료다.
