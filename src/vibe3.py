"""하네스 엔지니어링 & 내 업무 에이전트 — 9장.

장 모듈(v3_c1 … v3_c8 · v3_dev)이 만든 장을 제목으로 모아 OUTLINE 순서로 다시 엮는다.
옮겨 간 장은 꼬리표 · 실습 번호 · 「N장」 참조를 새 장 번호로 바꾼다 (옛 2~8장 → 새 번호 OLD).
실습: 모두 팀 업무 협업 툴(labs/team_board) 하나
"""
import importlib
import os
import re

import v3kit
from v3kit import agenda, cover

CHAPTERS = [f"v3_c{i}" for i in range(1, 9)] + ["v3_dev", "v3_scope"]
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
    "회의록 업무 분담", "설계서와 하네스 부품", "요청 쓰는 법",   # 2026-11-30 삭제 요청
    "실습 2 진행", "실습 2 확인", "만들어진 업무 하네스",   # 실습 8 가볍게
    "[실습 2] 회의록 업무 하네스", "업무 하네스 만들기", "업무 하네스 실행", "같은 Harness · 다른 팀",   # 2026-11-30 실습 8 삭제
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


# ── 새 구성 — 개념마다 「설명 → 바로 그 실습」 한 번씩 (2026-11-29 「계속 중복」 정리) ──────────────
AGENDA = [("1장", "하네스 엔지니어링", "모델을 감싸는 환경"), ("2장", ".claude 폴더", "실습 환경 · 구조 · 위치 · CLAUDE.md"),
          ("3장", "MCP 연결", "협업 툴 DB 보기 · 테스트"), ("4장", "Skill", "반복 업무 · 절차 고정"),
          ("5장", "통제 · Hook", "DB 쓰기 막기"), ("6장", "Sub Agent · 검증", "동시에 여러 일"),
          ("7장", "멀티에이전트 오케스트레이션", "피드백 → Harness → 개발팀 Agent"), ("8장", "업무 분석 · 내 업무 하네스", "입력 → 판단 → 처리 → 산출물"),
          ("9장", "오픈소스 하네스", "남이 만든 하네스 · 플러그인"), ("10장", "하네스 키우기", "피드백 → 하네스 한 줄")]
v3kit.AGENDA[:] = AGENDA
OLD = {"2": "8", "3": "3", "4": "2", "5": "4", "6": "5", "7": "6", "8": "9"}           # 옛 장 → 새 장
LABS = {"2": "8"}                                                                     # 옛 실습 번호 → 새 번호 (설계서만 남음)
PICKS = ["Claude가 작업할 때 참고하는 것", "프로젝트 폴더 구조 · .claude/", "하네스 적용 범위", "범위 충돌 처리", "부품별 로드 · 실행 시점", "부탁 · 절차 · 강제"]
OUTLINE = [
    None,                                                                            # 1장 = v3_c1 그대로
    ["[실습 2] 실습 환경 준비", "실습 2 · 1단계 VS Code 설치", "실습 2 · 2단계 Claude Code 확장", "실습 2 · 3단계 Claude Code 로그인", "Claude Code 설치 · Windows", "설치 문제 해결 · Windows", "실습 2 · 4단계 실습 파일 받기", "실습 2 · 5단계 폴더 열기 · 신뢰", "실습 2 · 6단계 협업 툴 켜기", "실습 앱 · 팀 업무 협업 툴", "실습 앱 폴더"] + PICKS + ["컨텍스트의 구성", "압축 뒤에 남는 하네스"],
    ["규격 없는 연결", "USB-C 비유", "MCP 호출 순서", "노션 MCP", "Gmail MCP", "구글 드라이브 MCP",
     "필요한 도구만 열기", "[실습 3-1] MCP 도구 만들기", "기본 도구 DB 조회", "MCP 도구 정하기", "MCP 도구 DB 조회", "기본 도구 vs MCP 도구",
     "[실습 3-2] 공개 MCP 연결 · Microsoft Learn", "공개 MCP로 공식 문서 찾기"],
    ["업무 매뉴얼 비유", "Skill의 정의", "Skill 폴더 구조", "frontmatter 필수 항목", "Skill 호출 시점", "description 비교",
     "[실습 4-1] 회의 브리핑 → Skill", "브리핑 프롬프트", "프롬프트 → Skill", "meeting-brief Skill",
     "[실습 4-2] 내 반복 업무 → Skill", "내 반복 업무 후보"],
    ["Replit 운영 DB 삭제 사고", "프롬프트 주입", "3중 차단 장치", "허용 · 확인 · 차단 목록", "부탁 vs Hook", "보안 검색대 비유", "Hook 동작 순서",
     "[실습 5-1] DB 쓰기 막기 → Hook", "DB 쓰기 막기 · Hook", "민감정보 · 외부 공유 가드레일"],
    ["Sub Agent의 흐름", "Sub Agent 정의 파일", "[실습 6-1] 동시에 여러 일 → Sub Agent", "동시에 여러 일 · Sub Agent",
     "검증 루프", "검증 기준", "[실습 6-2] 내 업무 → Sub Agent", "Sub Agent 후보 업무"],
    ["IT 기업 조직 구성", "[실습 7] 멀티에이전트 오케스트레이션", "피드백.md", "Harness · revfactory", "개발팀 하네스 만들기", "만들어진 개발팀", "오케스트레이션 실행", "결과 · 기한 지남 · 상태 변경 · 삭제", "E2E 테스트 · QA Agent", "완성된 .claude 폴더"],
    "2",                                                                             # 8장 = 옛 2장(업무 분석 · 설계서) 그대로
    ["플러그인 · 하네스 묶음", "많이 쓰는 공개 하네스", "Superpowers 설치와 Skill",
     "설치 전 점검 항목"],
    ["수정 요청 반영 루프", "수정 요청별 반영 위치", "하네스 운영", "마무리"],
]


def _title(s):
    return re.search(r'data-title="([^"]*)"', s).group(1)


def _retag(s, ch, origin):
    if origin.isdigit() and origin != "1":                                     # 옛 2 ~ 8장에서 온 장
        s = re.sub(r"실습 ([2-7])(?![\d-])", lambda m: "실습 " + LABS.get(m.group(1), m.group(1)), s)
    if origin.isdigit():                                                       # 옛 장 모듈의 「N장」 참조
        s = re.sub(r"(?<![\d.])([2-8])장", lambda m: OLD[m.group(1)] + "장", s)
    return re.sub(r'<span class="tag">[^<]*</span>', f'<span class="tag">{ch}장</span>', s, count=1)


def slides():
    from deck import divider
    from v3kit import pick
    pool, order = {}, {}
    for mod in _mods():
        origin = mod.__name__.replace("v3_c", "").replace("v3_", "")
        order[origin] = []
        for x in mod.slides():
            t = _title(x)
            if t in DROP or 'class="slide dk divider"' in x:
                continue
            pool[t] = (x, origin)
            order[origin].append(t)
    import bg1
    import pbgu
    import v3_dev
    from deck import light
    pool["프로젝트 폴더 구조 · .claude/"] = (v3_dev.folder_slide(), "dev")
    for x in v3_dev.setup_slides():
        pool[_title(x)] = (x, "dev")
    pool["플러그인 · 하네스 묶음"] = (light("플러그인 · 하네스 묶음", pbgu.plugin_pack(), ""), "dev")
    pool["마무리"] = (light("마무리", bg1.closing(), ""), "dev")
    for t in PICKS + [t for o in OUTLINE if isinstance(o, list) for t in o]:   # 목록에 있는데 장 모듈에 없으면 posco-dx 장에서
        if t not in pool:
            pool[t] = (pick(t, ""), "pick")
    outline = [order["1"] if o is None else (order[o] if isinstance(o, str) else o) for o in OUTLINE]
    out = [cover(), agenda()]
    for n, ((_, title, _sub), titles) in enumerate(zip(AGENDA, outline), 1):
        out.append(divider(f"{n:02d}", title, ""))
        for t in titles:
            x, origin = pool.pop(t)                                              # 없는 제목이면 KeyError — 목록 오타
            out.append(_retag(x, n, origin))
    if pool:
        print("뺀 장 (중복 · 옛 회의록 실습):", len(pool))
    return out
