"""1장 하네스 엔지니어링 (30분).

LLM · 도구가 필요한 이유(평택대 교안) → 에이전트 다시 보기 → 프롬프트 · 컨텍스트 · 하네스 → 하네스 개념(마구 비유 · 정의 · 부품) → 같은 모델 · 다른 하네스.
"""
import anim
import viz2
from anim import _D, _t, BG, K, N, O, S, W
from deck import ba, divider, flow, light
from hx import code, esc, note, two
from v3kit import phmap, pick
import ptu
import bg1

CSS = ptu.CSS + bg1.CSS

T = "1장"


# ── 그림: 모델 + 하네스 = 에이전트 ─────────────────────
def anatomy():
    """가운데 모델 · 둘레에 하네스 부품이 하나씩 붙고 · 바깥 테두리가 에이전트. 10초 · 한 번.
    참고: Claude Code 「How Claude Code works」(모델을 감싼 층 = agentic harness) · IBM 「AI Model vs Agentic Harness」(모델 ⊂ 하네스 ⊂ 에이전트)."""
    d = _D("c1a", 10)
    s = (f'<g {d.show(78)}><rect x="16" y="8" width="1128" height="414" rx="22" fill="none" stroke="{N}" stroke-width="3" stroke-dasharray="9 7"/>'
         + _t(40, 34, "에이전트 = 모델 + 하네스", "tt", "start", 'style="font-size:21px"') + "</g>")
    s += (f'<g {d.show(12)}><rect x="60" y="56" width="1040" height="346" rx="18" fill="#EEF2F7" stroke="{K}" stroke-width="2.5"/>'
          + _t(1080, 80, "하네스 · 모델을 감싼 나머지 전부", "tn", "end", f'style="fill:{K}"') + "</g>")
    parts = [(110, 110, "내장 도구", "Claude Code 기본 · 읽기 · 쓰기 · 실행"), (110, 210, "지시", "CLAUDE.md · 4장"), (110, 310, "절차", "Skill · 5장"),
             (820, 110, "외부 도구", "MCP · 3장"), (820, 210, "통제", "권한 · Hook · 6장"), (820, 310, "검증", "검토 Agent · 7장")]
    for i, (x, y, h, sub) in enumerate(parts):
        t = 22 + i * 8
        cx = x + 230 if x < 500 else x
        s += (f'<g {d.show(t)}><path d="M{cx} {y + 33} L{580 if x < 500 else 580} 230" stroke="{G_}" stroke-width="2" stroke-dasharray="5 5"/>'
              f'<rect x="{x}" y="{y}" width="230" height="66" rx="12" fill="{W}" stroke="{K}" stroke-width="2.2"/>'
              + _t(x + 115, y + 23, h, "tn", extra='style="font-size:17px"') + _t(x + 115, y + 47, sub, "ts", extra='style="font-size:13.5px"') + "</g>")
    s += (f'<g {d.show(2)}><rect x="470" y="180" width="220" height="100" rx="16" fill="#FFF3E6" stroke="{O}" stroke-width="3"/>'
          + _t(580, 218, "모델", "tt", extra='style="font-size:22px"') + _t(580, 250, "판단 · 작성", "ts") + "</g>")
    return d.svg(1160, 430, s)


G_ = "#D9DDE3"


# ── 부품 한 장 ─────────────────────────────────────────
def part(title, without, piece, example, ch, file, text):
    """없으면 생기는 일 → 부품 → 회의록 예 · 실제 파일 조각 · 다루는 차시."""
    body = flow([("없으면", without), (piece[0], piece[1]), ("회의록 예", example)], hl=1)
    body += code(file, esc(text)) + note("다루는 차시", ch)
    return light(title, body, T)


def slides():
    """평택대 교안 도입 흐름 — 연표 → AI 활용 방식의 변화 → LLM(가운데 모델) → 프롬프트 → 컨텍스트(책상) → 컨텍스트 엔지니어링 · 한계 → 도구 → 에이전트 → 에이전트만의 한계 → 마구 · 하네스
    → 같은 모델 · 다른 하네스."""
    from stats_hx import src
    import pbgu
    prompt = ("너는 회의록 정리 담당이다.\n"
              "아래 회의록에서 할 일만 뽑아\n"
              "담당 · 기한 · 할 일 표로 정리해 줘.\n\n"
              "(회의록 본문을 여기에 붙여 넣기)")
    answer = ("| 할 일             | 담당 | 기한     |\n"
              "| 보안팀 미팅 잡기  | 준호 | 미정     |\n"
              "| 메일 서버 수정 배포 | —    | 11/12    |\n\n"
              "→ 표는 대화창에만 · 저장 · 다음 주 반복은 사람")
    before = ("· 인증 방식 변경 검토 — 준호\n· 보안팀 미팅 — 11/14\n· 메일 서버 수정\n\n"
              "기한을 지어냄 · 담당 빠짐 · 근거 없음")
    after = ("결정 1 · 할 일 2 · 기한 미정 1\n"
             "· 보안팀 미팅 잡기 — 준호 · 기한 미정\n  근거: 「언제까지인지 정하지 않음」\n"
             "· 메일 발송 서버 수정 배포 — 11/12\n  근거: 「11/12 수정 배포 예정」")
    CE = ("Anthropic · Effective context engineering (2025.9)", "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents")
    return [
        divider("01", "하네스 엔지니어링", ""),
        # B. AI 활용 방식의 변화 — 프롬프트 → 컨텍스트 → 에이전트 → 하네스
        pick("채팅 → 에이전트 → 하네스", T),
        light("AI 활용 방식의 변화", pbgu.shift(), T),
        light("LLM", ptu.llm(), T),
        light("도구가 필요한 이유", ptu.token_pick() + note("역할", "무엇을 부를지는 LLM · 실행은 도구"), T),
        # 프롬프트 — 배경(같은 업무 · 다른 질문) → 개념(네 부분) → 한계
        light("같은 업무 · 다른 질문", bg1.ask_diff()
              + note("2022.11 ChatGPT 이후", "질문 문장에 따라 답이 달라짐"), T),
        light("프롬프트 엔지니어링", bg1.prompt_parts(), T),
        light("프롬프트만의 한계", flow([("회의록 열기", "사람"), ("복사 · 붙여 넣기", "사람"), ("형식 다시 설명", "사람"), ("답 받기", "모델"),
                                     ("표로 옮겨 저장", "사람")], hl=3), T),
        # 컨텍스트 — 배경(자료 없이 · 자료와 함께) → 비유(책상) → 개념(고르기) → 한계
        light("자료 없이 · 자료와 함께", bg1.shown_only()
              + note("모델이 읽는 것", "대화에 들어온 글만 · 넣어 준 자료가 답을 좌우"), T),
        light("컨텍스트", phmap("office_desk.webp", "사무실 책상", "사진 · Abbie Rowe (NARA) · 퍼블릭 도메인", "https://commons.wikimedia.org/wiki/File:Photograph_of_a_desk_in_a_White_House_office_-_NARA_-_199463.jpg", viz2.maprows([
            ("책상", "컨텍스트 창", "모델이 한 번에 읽는 글 전부"), ("책상 크기", "컨텍스트 한도", "넘치면 못 올림"),
            ("맨 위 지시 메모", "프롬프트", "질문 · 역할 · 형식"), ("펼쳐 둔 서류", "보여 준 자료", "회의록 · 규칙 메모"),
            ("책상 밖 서류", "모름", "보여 주지 않으면 추측")], "책상", "컨텍스트")), T),
        light("대화와 컨텍스트", bg1.turn_reread()
              + note("턴마다", "요청 · 답이 컨텍스트에 쌓이고 모델은 처음부터 전부 다시 읽음 · 기억이 아니라 다시 읽기"), T),
        light("컨텍스트 엔지니어링", pbgu.ctx_eng() + src(CE), T),
        light("컨텍스트와 메모리", bg1.kv_memory() + src(("TrendForce · AI Inference Rewriting the Memory Market (2026.7.7)", "https://www.trendforce.com/insights/ai-inference-drives-memory-demand")), T),
        light("컨텍스트만의 한계", bg1.ctx_limit(), T),
        # 컨텍스트로도 안 되는 이유 → 에이전트 (도구는 LLM 바로 뒤)
        light("채팅과 에이전트", bg1.chat_agent(), T),
        light("신입 인턴 비유", phmap("office_worker.webp", "지시를 받아 일하는 신입", "사진 · Bill Branson (NCI) · 퍼블릭 도메인", "https://commons.wikimedia.org/wiki/File:Young_woman_working.jpg", viz2.maprows([
            ("팀장의 지시", "사용자 요청", ""), ("다음 할 일을 정함", "모델 판단", ""),
            ("파일로 직접 처리", "도구 실행", ""), ("결과를 보고 다음 일", "결과가 컨텍스트에", ""),
            ("다 됐으면 보고", "답 · 루프 끝", "")], "인턴", "에이전트")), T),
        light("에이전트 루프", bg1.agent_loop() + src(("Claude Code 문서 · How Claude Code works", "https://code.claude.com/docs/en/how-claude-code-works")), T),
        light("컨텍스트와 메모리값", bg1.memory_chain() + src(("TrendForce · 2026.7.21", "https://www.trendforce.com/presscenter/news/20260721-13148.html"),
                                                          ("TrendForce · 4Q26 계약가 전망 (2026.9.30)", "https://www.trendforce.com/presscenter/news/20260930-13258.html")), T),
        pick("AI가 맡을 수 있는 작업 길이 (METR)", T),
        light("에이전트만의 한계", flow([("지시 한 번", "사람"), ("도구 수십 번", "AI · 사람은 안 봄"), ("결과 보고", "AI"), ("최종 확인", "사람")], hl=1)
              + viz2.tiles([("규칙을 놓침", "「원본은 고치지 마」"), ("위험한 실행", "원본 덮어쓰기 · 슬랙 발송"),
                            ("덜 된 결과", "대조 없이 「다 했다」")], 3), T),
        # C. 하네스 — 비유 → 정의
        pick("Harness = 마구(馬具)", T),
        pick("마구와 하네스 부품", T, drop_notes=True),
        light("모델과 하네스", anatomy(), T),
        # 멀티에이전트 오케스트레이션 — 배경(단일 Agent 한계) → 비유(여러 말 · 한 마차) → 동작(패턴 · 위임 · 타임라인) → 효과
        pick("단일 Agent의 한계", T),
        pick("여러 말, 한 마차", T),
        pick("오케스트레이션 패턴", T),
        pick("Sub Agent 위임 구조", T),
        pick("실행 타임라인", T),
        pick("멀티에이전트의 효과와 한계", T),
        # D. 같은 모델, 다른 하네스
        pick("같은 모델의 하네스별 점수", T),
        pick("같은 문제 · 하네스별 작업량", T, repl=[("남의 점수 대신 우리 과제로 직접 잰다 (Ch8)", "남의 점수 대신 내 업무로 직접 확인")]),
        pick("포켓몬 하네스 변화", T),
        pick("같은 모델 · 다른 하네스", T),
        ba("회의록 정리 하네스 전후", T, before, after, note="원본 · 11/10 주간회의 · 같은 모델 · 하네스만 다름"),
    ]
