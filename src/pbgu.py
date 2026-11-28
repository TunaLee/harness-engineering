"""평택대 교안(pyeongtaek-univ src/pai.py) 도입 장 — AI 활용 방식의 변화 · 컨텍스트 엔지니어링 · 컨텍스트만의 한계.
사과 예시를 회의록 업무(labs/meeting_agent)로 바꿔 옮김. 11/10 결과 숫자는 solution 결과(할 일 2 · 기한 미정 1).
"""
from anim import BG, K, N, O, OK, R, S, W, _D, _t


def shift():
    """가운데 모델 → 질문(프롬프트) → 자료(컨텍스트) → 도구 · 반복(에이전틱 AI) → 규칙 · 권한 · 확인(하네스).
    고리가 하나씩 생기고 오른쪽 줄이 함께 나타남. 12초."""
    d = _D("hbs", 12)
    pc = lambda t: t / 12 * 100  # noqa: E731
    cx, cy = 236, 214
    rings = [(200, "#FFF3E6", O, 2.5, "규칙 · 권한 · 확인", 9), (164, "#EEF2F7", K, 1.5, "도구 · 반복", 6.5),
             (124, "#DCE5F0", K, 1.5, "자료", 4), (84, "#C9D6E6", K, 1.5, "질문", 1.5)]
    s = ""
    inner = [164, 124, 84, 44]
    for (r, fill, st, sw, lab, t), r_in in zip(rings, inner):
        s += (f'<g {d.show(pc(t))}><circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{st}" stroke-width="{sw}"/>'
              + _t(cx, cy - (r + r_in) / 2, lab, "tn", extra=f'style="font-size:13.5px;fill:{O if st == O else N}"') + "</g>")
    s += (f'<g {d.show(pc(.3))}><circle cx="{cx}" cy="{cy}" r="44" fill="{N}"/>'
          + _t(cx, cy, "모델", "tw", extra='style="font-size:17px"') + "</g>")
    rows = [("프롬프트 엔지니어링", "질문 한 번을 잘 쓰기", "역할 · 형식을 넣은 질문", 1.5, K),
            ("컨텍스트 엔지니어링", "보여 줄 자료 고르기", "회의록 · 규칙 메모", 4, K),
            ("에이전틱 AI", "AI 가 도구로 직접 실행 · 반복", "읽기 · 실행 · 저장 · 확인", 6.5, K),
            ("하네스 엔지니어링", "일하는 환경 전체를 설계", "CLAUDE.md · Skill · Hook", 9, O)]
    for i, (name, what, ex, t, c) in enumerate(rows):
        y = 22 + i * 100
        hl = c == O
        s += (f'<g {d.show(pc(t))}><rect x="490" y="{y}" width="660" height="84" rx="14" fill="{"#FFF8F1" if hl else W}" '
              f'stroke="{O if hl else "#C9CFD8"}" stroke-width="{2.5 if hl else 2}"/>'
              f'<circle cx="524" cy="{y + 42}" r="17" fill="{c}"/>' + _t(524, y + 42, i + 1, "tw", extra='style="font-size:16px"')
              + _t(556, y + 28, name, "tt", "start", f'style="font-size:20px;fill:{"#EF6C00" if hl else N}"')
              + _t(556, y + 60, what, "ts", "start", 'style="font-size:15px"')
              + _t(1130, y + 42, ex, "tn", "end", f'style="font-size:14.5px;fill:{"#EF6C00" if hl else K}"') + "</g>")
    return d.svg(1160, 430, s)


# 종류별 색 — 공식 도해의 지시 · 도구 · 문서 · 기억 · 대화 기록
CAT = {"지시": ("#4A86E8", "#EEF4FD"), "도구": (O, "#FFF3E6"), "자료": (OK, "#EAF5EB"),
       "기억": ("#7E57C2", "#F1ECFA"), "대화": ("#8A94A3", "#F4F6F9")}


def _cw(txt, fs=14):
    """카드 폭 — 한글 · 영문 · 숫자 · 빈칸 대략 폭."""
    return 26 + sum(fs if ord(c) > 0x3000 else fs * .6 for c in txt)



def ctx_eng():
    """컨텍스트 엔지니어링 — Anthropic 「Prompt engineering vs. context engineering」 도해 구조.
    가운데 컨텍스트 창에 지시 · 질문(프롬프트)만 있음 → 왼쪽 「줄 수 있는 것」(도구 · 자료 · 기억 · 대화 기록) →
    고른 것만 창으로(도구 목록 · 회의록 · 규칙 메모 · 정리 형식 · 회의록 대화) · 나머지는 뺌 → 모델이 창을 읽고 답.
    13초 · 한 번."""
    D = 13
    d = _D("hbe", D)
    pc = lambda t: t / D * 100  # noqa: E731
    s = (_t(14, 24, "줄 수 있는 것", "tn", "start", 'style="font-size:15px"')
         + _t(645, 24, "컨텍스트 창 · 모델이 읽는 것", "tn", "middle", 'style="font-size:15px"'))
    # 왼쪽 · 줄 수 있는 것 (종류별 줄) — (종류, y, [(이름, 고름 여부)])
    pile = [("도구", 66, [("파일 읽기", 1), ("노션 읽기", 1), ("웹 검색", 0)]), ("도구", 108, [("메일 보내기", 0)]),
            ("자료", 164, [("11/10 회의록", 1), ("규칙 메모", 1)]), ("자료", 206, [("다른 팀 회의록 20개", 0)]),
            ("기억", 262, [("지난 정리 형식", 1)]), ("대화", 318, [("회의록 대화", 1), ("보고서 대화", 0)])]
    label = {66: "도구", 164: "자료", 262: "기억", 318: "대화 기록"}
    pos, body, dim = {}, "", ""
    for cat, y, items in pile:
        x = 92
        st, fill = CAT[cat]
        for name, keep in items:
            w = _cw(name)
            pos[name] = (x, y, w)
            body += (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="34" rx="8" fill="{fill}" stroke="{st}" stroke-width="2"/>'
                     + _t(x + 13, y + 17, name, "tn", "start", 'style="font-size:14px"'))
            if not keep:
                dim += (f'<rect x="{x - 3}" y="{y - 3}" width="{w + 6:.0f}" height="40" rx="9" fill="#FFFFFF" opacity=".72"/>'
                        + _t(x + w + 8, y + 17, "뺌", "ts", "start", 'style="font-size:12.5px"'))
            x += w + 10
        if y in label:
            body += _t(14, y + 17, label[y], "ts", "start", 'style="font-size:13.5px;font-weight:700"')
    s += (f'<g {d.show(pc(1.8))}><rect x="0" y="40" width="404" height="330" rx="16" fill="none" stroke="#C9CFD8" '
          f'stroke-width="2" stroke-dasharray="7 6"/>{body}</g>')
    s += (f'<g {d.show(pc(4.2))}><path d="M410 214 H462" stroke="{N}" stroke-width="3" marker-end="url(#{d.id("k")})"/>'
          + _t(436, 196, "고르기", "to", "middle", 'style="font-size:14px"') + "</g>")
    # 가운데 · 컨텍스트 창
    s += f'<rect x="470" y="40" width="350" height="340" rx="16" fill="#FBFCFE" stroke="{N}" stroke-width="2.5" stroke-dasharray="9 6"/>'
    blocks = [(f"지시 · 역할 · 표 형식", "지시", .8, [], 1),
              ("도구 목록 · 파일 읽기 · 노션 읽기", "도구", 4.6, ["파일 읽기", "노션 읽기"], 0),
              ("11/10 주간회의 회의록", "자료", 5.4, ["11/10 회의록"], 0),
              ("규칙 메모 · 기한 없으면 「기한 미정」", "자료", 6.2, ["규칙 메모"], 0),
              ("지난 정리 형식 · 할 일 표", "기억", 7.0, ["지난 정리 형식"], 0),
              ("대화 기록 · 회의록 대화", "대화", 7.8, ["회의록 대화"], 0),
              ("질문 「11/10 할 일 정리해 줘」", "지시", .8, [], 1)]
    for i, (txt, cat, t, srcs, prompt) in enumerate(blocks):
        y = 56 + i * 46
        st, fill = CAT[cat]
        s += (f'<g {d.show(pc(t))}><rect x="484" y="{y}" width="322" height="38" rx="9" fill="{fill}" stroke="{st}" stroke-width="2.2"/>'
              + _t(498, y + 19, txt, "tn", "start", 'style="font-size:14px"')
              + (_t(796, y + 19, "프롬프트", "ts", "end", f'style="font-size:12.5px;font-weight:800;fill:{st}"') if prompt else "")
              + "</g>")
        for nm in srcs:   # 고른 카드에 주황 테두리
            x, yy, w = pos[nm]
            s += (f'<rect x="{x - 3}" y="{yy - 3}" width="{w + 6:.0f}" height="40" rx="9" fill="none" stroke="{O}" '
                  f'stroke-width="3" {d.show(pc(t))}/>')
    s += f'<g {d.show(pc(8.6))}>{dim}</g>'
    # 오른쪽 · 모델 → 답
    s += (f'<g {d.show(pc(9.6))}><path d="M824 100 H958" stroke="{N}" stroke-width="3" marker-end="url(#{d.id("k")})"/>'
          + _t(890, 84, "창 전체를 읽음", "ts", "middle", 'style="font-size:13px"')
          + f'<circle cx="1000" cy="100" r="36" fill="{N}"/>' + _t(1000, 100, "모델", "tw", "middle", 'style="font-size:17px"') + "</g>")
    s += (f'<g {d.show(pc(10.4))}><path d="M1000 138 V164" stroke="{N}" stroke-width="3" marker-end="url(#{d.id("k")})"/>'
          f'<rect x="866" y="170" width="290" height="136" rx="14" fill="{W}" stroke="{K}" stroke-width="2.2"/>'
          + _t(886, 196, "답", "tn", "start", 'style="font-size:15px"')
          + _t(886, 226, "할 일 2 · 기한 미정 1", "tn", "start", 'style="font-size:15px"')
          + _t(886, 254, "담당 · 기한 · 근거 표", "tn", "start", 'style="font-size:15px"')
          + _t(886, 282, "규칙 메모 · 정리 형식대로", "ts", "start", 'style="font-size:14px"') + "</g>")
    # 프롬프트 · 컨텍스트가 가리키는 범위
    s += (f'<g {d.show(pc(11.4))}><rect x="866" y="326" width="290" height="38" rx="19" fill="#EEF4FD" stroke="#4A86E8" stroke-width="2"/>'
          + _t(1011, 345, "프롬프트 · 지시 · 질문 두 칸", "tn", "middle", 'style="font-size:14px;fill:#2F5FB3"')
          + f'<rect x="866" y="374" width="290" height="38" rx="19" fill="{N}"/>'
          + _t(1011, 393, "컨텍스트 · 창 전체 · 넣을 것과 뺄 것", "tw", "middle", 'style="font-size:14px"') + "</g>")
    return d.svg(1160, 430, s)


def ctx_limit():
    """컨텍스트만의 한계 — 자료 · 기준표가 창에 있어도 요청 한 번에 모델은 한 단계만 하고 멈춤 → 다음 단계 · 확인은 사람이
    다시 요청(다섯 번). 다음 장 「에이전틱 AI」의 「스스로 반복」과 짝. 14초 · 한 번."""
    D = 14
    d = _D("hbl", D)
    pc = lambda t: t / D * 100  # noqa: E731
    steps = [("회의록 읽기", "「회의록 읽어 줘」"), ("할 일 뽑기", "「할 일 뽑아 줘」"), ("표로 저장", "「표로 저장해 줘」"),
             ("원본 대조", "「원본과 맞는지 봐 줘」"), ("틀린 곳 고치기", "「틀린 곳 고쳐 줘」")]
    xs = [28 + i * 226 for i in range(len(steps))]
    ts_ = [.8 + i * 2.3 for i in range(len(steps))]
    s = (_t(28, 30, "목표 · 11/10 회의록 할 일 표", "tn", "start", 'style="font-size:16px"')
         + _t(1132, 30, "컨텍스트 · 회의록 · 규칙 메모 · 정리 형식 준비됨", "ts", "end", 'style="font-size:13.5px"'))
    for i, ((name, req), x, t) in enumerate(zip(steps, xs, ts_)):
        s += (f'<rect x="{x}" y="186" width="200" height="70" rx="12" fill="none" stroke="#C9CFD8" stroke-width="2" stroke-dasharray="6 5"/>'
              + _t(x + 100, 221, f"{i + 1}. {name}", "ts", "middle", 'style="font-size:15px"'))
        s += (f'<g {d.show(pc(t))}><rect x="{x}" y="66" width="200" height="64" rx="12" fill="#EEF4FD" stroke="#4A86E8" stroke-width="2"/>'
              + _t(x + 14, 86, "사람 요청", "ts", "start", 'style="font-size:12.5px;font-weight:700;fill:#2F5FB3"')
              + _t(x + 14, 112, req, "tn", "start", 'style="font-size:15px"') + "</g>")
        s += (f'<g {d.show(pc(t + .5))}><path d="M{x + 100} 134 V178" stroke="{N}" stroke-width="2.5" '
              f'marker-end="url(#{d.id("k")})"/></g>')
        s += (f'<g {d.show(pc(t + .9))}><rect x="{x}" y="186" width="200" height="70" rx="12" fill="{W}" stroke="{K}" stroke-width="2.5"/>'
              + _t(x + 100, 211, f"{i + 1}. {name}", "tn", "middle", 'style="font-size:16px"')
              + _t(x + 100, 237, "모델 · 한 단계", "ts", "middle", 'style="font-size:13px"') + "</g>")
        s += f'<g {d.show(pc(t + 1.5))}>' + _t(x + 100, 280, "멈춤 · 다음 요청 기다림", "ts", "middle", f'style="font-size:13px;fill:{R}"') + "</g>"
    # 아래 · 사람 요청 횟수 → 끝에 정리 두 칸
    s += f'<rect x="28" y="318" width="352" height="84" rx="14" fill="#EEF4FD" stroke="#4A86E8" stroke-width="2"/>'
    s += _t(52, 344, "사람 요청", "tn", "start", 'style="font-size:15px;fill:#2F5FB3"')
    for i, t in enumerate(ts_):
        end = ts_[i + 1] if i + 1 < len(ts_) else None
        s += f'<g {d.show(pc(t), pc(end) if end else None)}>' + _t(52, 378, f"{i + 1}번", "tt", "start", 'style="font-size:26px;fill:#2F5FB3"') + "</g>"
    s += (f'<g {d.show(pc(12.4))}><rect x="404" y="318" width="352" height="84" rx="14" fill="{W}" stroke="{K}" stroke-width="2"/>'
          + _t(428, 344, "모델", "tn", "start", 'style="font-size:15px"')
          + _t(428, 376, "요청 한 번에 한 단계 · 멈춤", "tn", "start", 'style="font-size:17px"') + "</g>")
    s += (f'<g {d.show(pc(12.9))}><rect x="780" y="318" width="352" height="84" rx="14" fill="#FDECEC" stroke="{R}" stroke-width="2"/>'
          + _t(804, 344, "사람", "tn", "start", f'style="font-size:15px;fill:{R}"')
          + _t(804, 376, "다음 단계 · 확인 · 다시 요청", "tn", "start", 'style="font-size:17px"') + "</g>")
    return d.svg(1160, 430, s)


def plugin_pack():
    """마켓플레이스의 플러그인 하나 = Skill · Agent · Hook · MCP 서버 묶음 → /plugin install 한 번 → 내 Claude Code 에 그대로. 10초."""
    d = _D("hbp", 10)
    pc = lambda t: t / 10 * 100  # noqa: E731
    chips = [("skills/", "Skill · 절차"), ("agents/", "Sub Agent · 역할"), ("hooks/", "Hook · 자동 검사"), (".mcp.json", "MCP 서버 · 외부 연결")]
    s = (f'<g {d.show(pc(.2))}><rect x="30" y="30" width="380" height="340" rx="16" fill="#FFF8F1" stroke="{O}" stroke-width="2.5"/>'
         + _t(56, 64, "플러그인", "tt", "start", 'style="font-size:22px"') + _t(56, 94, "하네스 묶음 · 마켓플레이스에서 받음", "ts", "start") + "</g>")
    s += (f'<g {d.show(pc(.2))}><rect x="660" y="30" width="470" height="340" rx="16" fill="{W}" stroke="{K}" stroke-width="2.5"/>'
          + _t(686, 64, "내 Claude Code", "tt", "start", 'style="font-size:22px"') + _t(686, 94, "~/.claude/plugins/", "tm", "start") + "</g>")
    for i, (a, b) in enumerate(chips):
        y = 118 + i * 60
        for x0, w, t in [(56, 330, .6 + i * .6), (686, 420, 4.6 + i * .5)]:
            s += (f'<g {d.show(pc(t))}><rect x="{x0}" y="{y}" width="{w}" height="46" rx="10" fill="{W}" stroke="{K}" stroke-width="2"/>'
                  + _t(x0 + 16, y + 23, a, "tm", "start", 'style="font-size:15px"') + _t(x0 + w - 16, y + 23, b, "ts", "end", 'style="font-size:14.5px"') + "</g>")
    s += (f'<g {d.show(pc(3.6))}><path d="M424 200 H640" stroke="{O}" stroke-width="4" marker-end="url(#{d.id("o")})"/>'
          + _t(532, 178, "/plugin install", "tm", extra=f'style="font-size:15px;fill:#EF6C00"') + _t(532, 224, "한 번에 설치", "ts") + "</g>")
    s += (f'<g {d.show(pc(7.4))}><rect x="300" y="388" width="560" height="38" rx="19" fill="{N}"/>'
          + _t(580, 407, "「/플러그인:Skill」 로 호출 · 예 /commit-commands:commit", "tw", extra='style="font-size:14.5px"') + "</g>")
    return d.svg(1160, 432, s)
