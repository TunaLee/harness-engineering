"""바이브코딩 온라인 강의 3장 — 하네스 엔지니어링 & 내 업무 에이전트 (180분).

차시마다 모듈 하나(v3_c1 … v3_c8)가 slides() 를 돌려준다. 공통 도구는 v3kit.
공통 업무: 회의록 → 할 일 정리 → 공유 초안 (labs/meeting_agent)
"""
import importlib
import os
import re

import v3kit
from v3kit import agenda, cover

CHAPTERS = [f"v3_c{i}" for i in range(1, 9)]
# V3_ONLY=v3_c1,v3_c2 → 그 차시만 (병렬 작업 확인용) · build.py 는 V3_OUT 으로 출력 경로를 바꾼다
ONLY = [x for x in os.environ.get("V3_ONLY", "").split(",") if x]


def _mods():
    for m in (ONLY or CHAPTERS):
        try:
            yield importlib.import_module(m)
        except ModuleNotFoundError as e:
            if e.name != m:
                raise


CSS = v3kit.CSS + "".join(getattr(m, "CSS", "") for m in _mods())


DROP = {  # 글 · 카드만 있는 장 — 그림 · 애니메이션 장과 같은 말을 하거나 강사가 말로 할 내용 (2026-11-29 「줄글 범벅」 정리)
    '업무 유형', '업무 쪼개기 틀', '회의록 정리 쪼개기', '주간 보고 쪼개기',
    '문의 1차 답변 쪼개기', '경비 증빙 대조 쪼개기', '설비 점검 보고 쪼개기', 'LOT 판정 재확인 쪼개기',
    '놓치기 쉬운 판단 기준', '나누는 기준 ① 되돌릴 수 있나', '나누는 기준 ② 책임이 따르나', '나누는 기준 ③ 문서화 가능 여부',
    '에이전트 설계 질문', '회의록 정리 설계서 예', '실습 자료 · 회의록', '11/10 주간 회의 원본',
    '실습 자료의 함정', '요청 항목 ① 목표', '요청 항목 ② 입력', '요청 항목 ③ 산출물',
    '요청 항목 ④ 하지 말 것', '노션 회의록', '내장 도구와 외부 도구', 'MCP 서버와 MCP 클라이언트',
    'MCP 도구 목록 예시', '로컬 서버와 URL 서버', 'MCP 연결 범위', '서비스별 연결 조건',
    '노션 MCP 등록 순서', '연결 상태 확인', '회사 계정 연결 제한', '연결 전 확인',
    '쓰기 도구 막기 예', '긴 작업의 문제', 'CLAUDE.md 자동 로드', 'CLAUDE.md에 적을 내용',
    '범위별 내용', '확인할 수 있는 문장', '포함 · 제외 항목', '생성 · 확인 명령',
    '반복 설명 문제', 'Skill 저장 위치', '자주 쓰는 추가 필드', '본문',
    '부속 파일과 스크립트', 'description 작성 규칙', '자동 호출과 직접 호출', '직접 호출 전용 Skill',
    'Skill과 command의 차이', 'CLAUDE.md vs Skill', '① 언제 쓰는지', '② 단계별 절차',
    '③ 산출물 형식', '④ 예시', '모호한 절차와 구체적 절차', 'Skill 후보 고르는 기준',
    'Anthropic 공개 Skill', '되돌릴 수 없는 행동', '확인이 필요한 행동', '권한 모드',
    '모드 바꾸기', '회의록 업무 권한 모드', '규칙 판단 순서', '사람 승인이 필요한 단계',
    'Hook 이벤트', 'settings.json 의 Hook 설정', '차단 스크립트 guard.py', '권한 규칙과 Hook',
    '개인정보', '외부 발송', '키 · 토큰', '읽은 글 속 지시',
    '완료처럼 보이는 결과', '사람 확인', '통과 · 실패 판정', '체크리스트 예',
    '11/10 정답 예시', '자동 테스트 예', '확인의 강도', '증거가 있는 보고',
    '자기 검증의 한계', 'Sub Agent', 'Sub Agent 저장 위치', '검토 Agent 설계',
    '검토 항목', '파일별 역할', '11/10 완성 에이전트 결과', '발송 확인 예시',
    '하네스 갱신', '수정 요청 반영 예', '하네스 변경 기록 예', '업무 루프 예시',
    '내 업무 적용 순서',
}


def slides():
    out = [cover(), agenda()]
    for mod in _mods():
        out += [x for x in mod.slides() if re.search(r'data-title="([^"]*)"', x).group(1) not in DROP]
    return out
