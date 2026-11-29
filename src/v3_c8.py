"""vibe3 8장 마무리 · 운영하며 키우기 (10분).

앞 차시(3장 ~ 7장)가 만든 파일을 모아 완성 에이전트로 보여 주고, 정리 결과를 Gmail 초안으로 공유(발송은 사람)한 뒤,
결과 → 사람의 수정 요청 → 하네스 반영 루프로 닫는다.
파일 내용은 labs/meeting_agent/solution 에서 그대로 읽는다.
"""
import anim
import viz2
from anim import BG, G, K, N, O, OK, S, W, _D, _path_dot, _t
from deck import divider, flow, light
from hx import code, esc, note, table
from v3kit import pick

T = "8장"


def run_anim():
    """요청 한 줄이 하네스 부품을 차례로 지나는 모습. 12초 · 한 번. 접두어 fin."""
    d = _D("fin", 12)
    MO = "#FFF3E6"
    steps = [("규칙 읽기", "원본은 읽기만", "CLAUDE.md", "4장"), ("절차 고르기", "meeting-notes", "Skill", "5장"),
             ("회의록 읽기", "notion-fetch", "노션 MCP", "3장"), ("결과 저장", "out/ · Hook 통과", "Hook", "6장"),
             ("검토", "원본과 대조", "검토 Agent", "7장"), ("메일 공유", "초안 · 확인 후 발송", "Gmail MCP", "6장")]
    s = (f'<g {d.show(1)}><rect x="330" y="8" width="500" height="44" rx="22" fill="{N}"/>'
         + _t(580, 31, "「11/10 회의록 정리 · 검토 뒤 메일 초안 써 줘」", "tw", extra='style="font-size:16px"') + "</g>")
    xs = [8 + i * 192 for i in range(6)]
    for i, (h, sub, part, ch) in enumerate(steps):
        x = xs[i]
        t0 = 8 + i * 13
        hu = i == 5
        s += (f'<g {d.show(3 + i * 2)}><rect x="{x}" y="86" width="168" height="34" rx="10" fill="{O if hu else K}"/>'
              + _t(x + 84, 104, part, "tw", extra='style="font-size:14.5px"') + "</g>")
        s += (f'<g {d.show(3 + i * 2)}><rect x="{x}" y="136" width="168" height="120" rx="14" fill="{W}" stroke="{G}" stroke-width="2.5"/>'
              + _t(x + 84, 182, h, "tt", extra='style="font-size:18px"') + _t(x + 84, 212, sub, "ts", extra='style="font-size:13.5px"') + "</g>")
        if ch:
            s += f'<g {d.show(3 + i * 2)}>' + _t(x + 84, 276, ch, "tn", extra=f'style="fill:{S};font-size:13px"') + "</g>"
        # 점이 닿으면 칸이 켜짐
        s += (f'<rect x="{x}" y="136" width="168" height="120" rx="14" fill="{MO}" fill-opacity=".6" stroke="{O}" stroke-width="3.5" '
              + d.a([(0, "opacity:0"), (t0 + 13, "opacity:0"), (t0 + 15, "opacity:1"), (100, "opacity:1")]) + "/>")
        s += f'<g {d.show(t0 + 15)}>' + _t(x + 84, 182, h, "tt", extra='style="font-size:18px"') + _t(x + 84, 212, sub, "ts", extra='style="font-size:13.5px"') + "</g>"
        if i < 5:
            s += f'<path d="M{x + 170} 196 H{x + 188}" stroke="{G}" stroke-width="3" marker-end="url(#{d.id("k")})" {d.show(4 + i * 2)}/>'
    s += _path_dot(d, [(580, 52), (580, 66), (92, 66), (92, 196)], 14, 20, O, 10)
    s += _path_dot(d, [(92, 196), (xs[5] + 84, 196)], 20, 88, O, 10)
    s += (f'<g {d.show(90)}><rect x="250" y="310" width="660" height="56" rx="14" fill="#E8F5E9" stroke="{OK}" stroke-width="3"/>'
          + _t(580, 339, "out/2026-11-10_정리.md · Gmail 초안 · 발송은 사람", "tt", extra=f'style="fill:{OK};font-size:18px"') + "</g>")
    return d.svg(1160, 380, s)


def _ba(title, ch, before, after, nlabel, ntext):
    """Before → After 두 칸 + 일반 메모 (deck.ba 의 메모는 「구성」 라벨이 고정이라 따로)."""
    b, a = before.replace("\n", "<br/>"), after.replace("\n", "<br/>")
    return light(title, f'<div class="ba"><div class="b"><div class="lab">Before</div><div class="q">{b}</div></div>'
                 f'<div class="arr">→</div><div class="a"><div class="lab">After</div><div class="q">{a}</div></div></div>'
                 + note(nlabel, ntext), ch)


def slides():
    t = T
    tree = ("meeting_agent/\n"
            "├── CLAUDE.md                          공통 원칙   4장\n"
            "├── .claude/\n"
            "│   ├── skills/meeting-notes/SKILL.md  정리 절차   5장\n"
            "│   ├── settings.json · hooks/guard.py 원본 보호   6장\n"
            "│   └── agents/notes-checker.md        검토        7장\n"
            "├── 원본/                              회의록 3개\n"
            "└── out/                               정리 결과\n"
            "\n+ 연결: 노션 MCP                       회의록 읽기 3장"
            "\n+ 연결: Gmail MCP                     메일 초안 · 발송은 ask 6장")
    out_md = ("# 11/10 주간 회의 정리\n"
              "결정 2 · 할 일 2 · 기한 미정 1\n"
              "| 할 일 | 담당 | 기한 | 상태 | 근거 |\n"
              "| 보안팀 미팅 잡기 | 이준호 | 기한 미정 | 진행 | 「준호님이 보안팀 미팅 잡기로」 |\n"
              "| 메일 서버 설정 수정 배포 | 정우 | 11/12 | 진행 | 「11/12 수정 배포 예정」 |\n"
              "지난 할 일(11/3) — 이탈 수치 정리 완료 · 메일 건 진행 · 배너 확인 필요\n"
              "메일 초안\n"
              "· 「첫 달 무료」 법무 검토 완료 · 그대로 사용\n"
              "· 휴대폰 인증 42% 이탈 → 보안팀 의견 먼저\n"
              "· 메일 발송 서버 문제 11/12 수정 배포")
    return [divider("08", "운영하며 키우기", "")] + [
        light("완성 에이전트 구성", '<div class="ctree">' + code("meeting_agent 하네스", esc(tree)) + "</div>"
              + note("같은 모델", "모델은 그대로 · 바뀐 것은 모델을 감싼 파일과 연결"), t),
        light("파일별 역할", viz2.maprows([
            ("CLAUDE.md", "원본은 읽기만 · 기한이 없으면 「기한 미정」", "4장 · 지시"),
            ("skills/meeting-notes", "결정 · 할 일 · 열린 질문 → 표 · 메일 초안 세 줄", "5장 · 절차"),
            ("settings.json · guard.py", "Edit · Write 직전 · 원본/ 이면 거부", "6장 · 통제"),
            ("agents/notes-checker", "원본과 대조 · 읽기 도구만 · 고치지 않음", "7장 · 검증"),
            ("노션 MCP", "찾기 · 읽기 도구만 · 쓰기 도구는 deny", "3장 · 도구"),
            ("Gmail MCP", "초안 만들기 · 보내기 도구는 매번 확인(ask)", "6장 · 공유")], "파일", "하는 일"), t),
        light("요청 처리 흐름", run_anim()
              + note("부품마다 한 가지", "규칙 · 절차 · 연결 · 막기 · 검토는 파일이 · 판단은 모델이 · 발송 승인은 사람이"), t),
        light("11/10 완성 에이전트 결과", code("out/2026-11-10_정리.md · 예", esc(out_md))
              + note("근거", "표의 줄마다 원본 회의록 문장 · 기한이 없던 보안팀 미팅은 「기한 미정」"), t),
        light("메일 공유", flow([("회의록", "노션 · 원본/"), ("회의록 정리 에이전트", "할 일 표 · out/"), ("Gmail 초안", "create_draft · 세 줄"),
                                 ("사람 확인", "Gmail 에서 읽고 고침"), ("발송", "send_message · ask")], hl=3)
              + viz2.tiles([("초안까지", "Skill · Gmail 초안 세 줄"), ("보내기 전", "권한 ask · 확인 창"),
                            ("보내지 않음", "개인정보 · 외부 주소")], 3)
              + note("6장 과 같음", "발송은 되돌릴 수 없는 행동 · 에이전트는 초안 · 사람이 보냄"), t),
        light("발송 확인 예시", '<div class="twocol"><div>' + viz2.maprows([
            ("「첫 달 무료」 법무 검토 완료", "마케팅팀", "보냄"),
            ("휴대폰 인증 42% 이탈", "마케팅팀", "보냄"),
            ("고객 명단 파일 공유", "—", "빼기 · 개인정보")], "초안 줄", "받는 사람")
              + '</div><div>' + code("Claude Code · 권한 확인 창 · 예", esc(
                  "gmail · send_message\n"
                  "to: marketing-team@example.com\n"
                  "subject: 11/10 주간 회의 정리 (세 줄)\n\n"
                  "Do you want to proceed?\n❯ 1. Yes\n  2. No")) + "</div></div>"
              + note("결과", "확인 창에서 받는 사람 · 내용을 본 뒤 Yes · 고객 명단 줄은 CLAUDE.md 규칙으로 처음부터 빠짐"), t),
        light("하네스 갱신", flow([("Agent", "회의록 정리"), ("사람", "결과 보고 수정 요청"), ("하네스 갱신", "CLAUDE.md · Skill · Hook"),
                                        ("다음 실행", "같은 요청이 안 나옴"), ("사람", "새로운 문제만 봄")], hl=2)
              + table(["사람이 본 것", "수정 요청", "하네스에 남긴 줄"], [
                  ("보안팀 미팅에 없는 기한이 붙음", "「원본에 없으면 비워 둬」", "CLAUDE.md · 기한이 없으면 「기한 미정」 · 지어내지 않는다"),
                  ("고객 명단 내용이 정리에 들어감", "「명단은 빼 줘」", "CLAUDE.md · 개인정보(고객 명단 등)는 결과에 옮기지 않는다"),
                  ("Claude가 원본 오타를 고침", "「원본은 손대지 마」", "Hook · guard.py 가 원본/ 수정을 거부")]), t),
        light("수정 요청 반영 루프", viz2.taste_loop(steps=[("① Agent가 정리", "회의록 → 할 일 표"), ("② 사람이 수정 요청", "결과 보고 말로 수정"),
                                                    ("③ Agent가 고침", "다시 정리"), ("④ 하네스에 반영", "CLAUDE.md · Skill · Hook")], unit="회의")
              + note("보는 것", "회의별 수정 요청 수 · 줄어드는지 확인"), t),
        light("수정 요청별 반영 위치", viz2.maprows([
            ("형식 · 문구", "Skill 예시", "「담당자를 맨 앞 열로」"), ("판단 기준", "CLAUDE.md", "「기한이 없으면 기한 미정」"),
            ("절대 안 됨", "Hook", "원본 수정 · 외부 발송"), ("다시 확인할 것", "검토 Agent", "빠진 할 일 대조")], "수정 요청", "반영 위치"), t),
        _ba("수정 요청 반영 예", t,
           "매주 같은 말 「담당자를 맨 앞 열로 해 줘」\n결과를 받을 때마다 다시 요청",
           "「방금 말한 것 Skill에 반영해 줘」 한 번\nSKILL.md 형식 줄이 | 담당 | 할 일 | 기한 | … 으로 바뀜",
           "효과", "다음 회의록부터 같은 요청이 안 나옴 · 사람은 새로 틀린 것만 봄"),
        light("하네스 변경 기록 예", code("git log --oneline -- CLAUDE.md .claude · 예", esc(
            "7d2a913 Skill: 담당자를 맨 앞 열로 (11/17 회의 수정 요청)\n"
            "4c81e0b CLAUDE.md: 금액은 원문 그대로 (11/10 회의 수정 요청)\n"
            "2f9b6d4 Hook: 원본/ 수정 차단 (실습 6)\n"
            "a03c5e7 Skill: meeting-notes 첫 버전 (실습 5)"))
              + viz2.tiles([("왜 바뀌었나", "커밋 메시지에 수정 요청 출처"), ("나빠지면", "그 커밋만 되돌리기")], 2), t),
        light("업무 루프 예시", viz2.loop_cases([
            ("주간 회의록 정리", "매주 월요일 회의 뒤", "회의록 하나씩 정리 · 검토", "모든 회의록 끝", "공유 초안 확인 · 발송"),
            ("정기 보고서", "매일 아침 8시", "데이터 모으기 · 표 · 요약", "보고서 완성", "확인 후 발송"),
            ("문의 1차 답변", "새 문의 메일", "규정 찾기 · 답변 초안", "초안 완성", "확인 후 회신"),
            ("경비 증빙 대조", "월말", "영수증 하나씩 규정과 대조", "목록 끝", "예외 건 판단"),
            ("계약서 조항 점검", "새 계약서", "조항 하나씩 기준과 비교", "조항 끝", "위험 조항 검토"),
            ("일정 취합", "매주 금요일", "팀원 일정 모으기 · 겹침 표시", "전원 취합", "일정 확정")])
              + note("공통", "목록 단위 반복 · 확인 기준 · 최종 승인은 사람"), t),
        light("내 업무 적용 순서", flow([("① 업무 하나", "매주 반복 · 결과가 파일"), ("② CLAUDE.md", "판단 기준 몇 줄"),
                                          ("③ Skill", "결과 보고 절차 고정"), ("④ Hook", "사고 날 곳 하나"), ("⑤ 검토 Agent", "확인 기준 세 개")], hl=0)
              + code("내 업무 폴더 · 첫 주", esc(
                  "내업무/\n"
                  "├── CLAUDE.md      ← 판단 기준 몇 줄부터\n"
                  "├── 원본/          ← 반복해서 받는 자료\n"
                  "└── out/           ← 결과 파일\n"
                  "   (.claude/ 의 skills · hooks · agents 는 수정 요청이 쌓일 때)"))
              + note("크게 만들지 않기", "처음엔 CLAUDE.md 한 장 · 수정 요청이 쌓일 때 부품을 더함"), t),
        pick("하네스는 사람이 키운다", t, repl=[("하네스는 사람이 키운다", "하네스 운영")]),
    ]
