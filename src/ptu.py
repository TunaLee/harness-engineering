"""평택대 교안(pyeongtaek-univ src/pnew.py)에서 가져온 장 — LLM · 도구가 필요한 이유(토큰 고르기). 3-1 맨 앞."""
from anim import K, N, O, OK, R, W, _D, _t


def llm():
    """LLM — 이름 풀이 → 글(토큰)을 읽고 쓰기만 함 → 도구 없이 못 하는 일(회의록 업무 예). 평택대 교안 「LLM」 · 1-1 과 같은 모양."""
    name = "".join(f'<div class="v26lN" style="--d:{d}s"><i>{c}</i><b>{en} · {ko}</b><small>{x}</small></div>'
                   for c, en, ko, x, d in [("L", "Large", "큰", "인터넷 · 책 · 코드 등 아주 많은 글로 학습", .2),
                                           ("L", "Language", "언어", "사람의 말 · 글 · 프로그래밍 언어", .7),
                                           ("M", "Model", "모델", "다음에 올 글 조각(토큰)을 고르는 계산", 1.2)])
    head = ('<div class="v26lH" style="--d:1.8s"><span>글 (토큰)</span><i></i><b>LLM</b><i></i><span>글 (토큰)</span>'
            '<em>읽고 쓰기만 하는 모델 · Claude · GPT · Gemini</em></div>')
    ok = "".join(f'<li style="--d:{d}s">{t}</li>' for t, d in [("질문 읽기", 2.8), ("답 쓰기", 3.1), ("코드를 글로 쓰기", 3.4)])
    no = "".join(f'<li style="--d:{d}s">{t}</li>' for t, d in [("회의록 파일 열기", 4.2), ("노션 페이지 읽기", 4.5), ("슬랙에 보내기", 4.8)])
    return (f'<div class="v26lNs">{name}</div>' + head + f'<div class="v26lG"><div class="v26lC ok" style="--d:2.6s"><b>할 수 있는 일</b><ul>{ok}</ul></div>'
            f'<div class="v26lC no" style="--d:4.0s"><b>도구 없이 못 하는 일</b><ul>{no}</ul></div></div>')


def token_pick(a=48217, b=29356):
    """평택대 교안 token_pick 그대로 · 10초. LLM 이 곱셈 답을 토큰 단위로 이어 씀 — 토큰마다 후보 셋 · 확률 막대(길이만 · 값은 예) → 셋째 토큰에서 강조 틀이
    후보 사이를 오가다 막대가 가장 길지 않은 후보에 멈춤 → 그럴듯한 틀린 답 · 오른쪽 계산 도구는 코드로 계산한 값.
    정답은 a*b 로 계산 · 틀린 토큰은 셋째 묶음 첫 자리만 바꾼 것. 20초 · 한 번 · 마지막 장면 = 셋째 토큰 후보 + 두 답."""
    d = _D("v26t", 10)
    pc = lambda t: t / 20 * 100  # noqa: E731
    ok = a * b
    g = f"{ok:,}".split(",")                                   # 1 · 415 · 458 · 252
    bad = ("7" if g[2][0] != "7" else "3") + g[2][1:]          # 758
    sw = lambda s, i, c: s[:i] + str(c) + s[i + 1:]  # noqa: E731
    # (후보 · 확률 예, 고른 번호, 창 시작, 고르는 때, 창 끝) — 막대 길이만 보이고 숫자는 적지 않음
    steps = [([(g[0] + ",", .86), (str(int(g[0]) + 1) + ",", .09), ("9", .05)], 0, .8, 3.0, 4.6),
             ([(g[1] + ",", .71), (sw(g[1], 2, (int(g[1][2]) - 1) % 10) + ",", .17),
               (sw(g[1], 2, (int(g[1][2]) + 1) % 10) + ",", .12)], 0, 4.6, 6.8, 8.4),
             ([(g[2] + ",", .38), (bad + ",", .34), (sw(g[2], 1, 1) + ",", .28)], 1, 8.4, 12.0, 14.0),
             ([(g[3], .80), (sw(g[3], 1, 6), .12), (sw(g[3], 0, 3), .08)], 0, 14.0, 15.6, 17.0)]
    toks = [st[0][st[1]][0] for st in steps]                   # 1, · 415, · 758, · 252
    cw = [30 + 16 * len(t) for t in toks]
    cx = [360 + sum(cw[:i]) + 10 * i for i in range(4)]
    ROW = [222, 286, 350]
    mono = 'style="font-size:{}px;fill:{}"'.format

    # 질문 줄 · 답 칸
    s = (f'<rect x="0" y="14" width="1160" height="80" rx="14" fill="#F4F6F9" stroke="#DDE3EA" stroke-width="1.5"/>'
         + _t(30, 54, f"{a:,} × {b:,} =", "tm", "start", mono(28, N)))
    for x, w in zip(cx, cw):
        s += f'<rect x="{x}" y="31" width="{w}" height="46" rx="10" fill="none" stroke="#C9CFD8" stroke-width="2" stroke-dasharray="5 5"/>'
    for i, (st, x, w) in enumerate(zip(steps, cx, cw)):
        s += (f'<g {d.show(pc(st[3] + .4))}><rect x="{x}" y="31" width="{w}" height="46" rx="10" fill="{W}" stroke="{K}" stroke-width="2"/>'
              + _t(x + w / 2, 55, toks[i], "tm", "middle", mono(26, N)) + "</g>")
    s += (f'<g {d.show(pc(17))}><rect x="{cx[2]}" y="31" width="{cw[2]}" height="46" rx="10" fill="#FDECEC" stroke="{R}" stroke-width="2.5"/>'
          + _t(cx[2] + cw[2] / 2, 55, toks[2], "tm", "middle", mono(26, R))
          + _t(cx[3] + cw[3] + 30, 55, "✕", "tt", "middle", f'style="font-size:30px;fill:{R}"') + "</g>")

    # 왼쪽 · LLM 이 토큰을 고르는 판
    s += (f'<rect x="0" y="110" width="748" height="310" rx="16" fill="{W}" stroke="#DDE3EA" stroke-width="1.5"/>'
          + _t(24, 142, "LLM · 다음 토큰을 확률로 골라 이어 씀", "tn", "start", 'style="font-size:17px"')
          + _t(724, 142, "후보 · 확률 막대는 예", "ts", "end", 'style="font-size:13.5px"'))

    def rows(k, cand, mark=None):
        """mark: {번호: (테두리 색, 칠, 막대 색, 꼬리표, 꼬리표 색)} — 강조할 줄."""
        r = _t(24, 180, f"토큰 {k + 1} / 4", "to", "start", 'style="font-size:15px"')
        for j, (tok, p) in enumerate(cand):
            y = ROW[j]
            m = (mark or {}).get(j)
            if m:
                r += f'<rect x="14" y="{y - 29}" width="720" height="58" rx="12" fill="{m[1]}" stroke="{m[0]}" stroke-width="3"/>'
            r += (_t(44, y, tok, "tm", "start", mono(26, N))
                  + f'<rect x="200" y="{y - 14}" width="{p * 480:.0f}" height="28" rx="6" fill="{m[2] if m else "#C9D3E0"}"/>')
            if m:
                r += _t(716, y, m[3], "to", "end", f'style="font-size:15px;fill:{m[4]}"')
        return r

    for k, (cand, pick, t0, tp, t1) in enumerate(steps):
        y = ROW[pick]
        body = f'<g {d.show(pc(tp))}><rect x="14" y="{y - 29}" width="720" height="58" rx="12" fill="#FFF3E6" stroke="{O}" stroke-width="3"/></g>'
        top = (f'<g {d.show(pc(tp))}><rect x="200" y="{y - 14}" width="{cand[pick][1] * 480:.0f}" height="28" rx="6" fill="{O}"/>'
               + _t(716, y, "고름", "to", "end") + "</g>")
        if k == 2:   # 셋째 토큰 · 강조 틀이 후보 사이를 오가다 멈춤 (확률로 뽑기)
            seq = [(9.6, 0), (10.0, 2), (10.4, 1), (10.8, 0), (11.2, 2), (11.6, 1)]
            st = [(0, "opacity:0;transform:translate(0px,0px)")]
            for (t, r_), nxt in zip(seq, seq[1:] + [(tp, None)]):
                dy = ROW[r_] - ROW[0]
                st += [(pc(t), f"opacity:1;transform:translate(0px,{dy}px)"),
                       (pc(nxt[0]) - .05, f"opacity:1;transform:translate(0px,{dy}px)")]
            st += [(pc(tp) + .3, f"opacity:0;transform:translate(0px,{ROW[1] - ROW[0]}px)"), (100, "opacity:0")]
            body = (f'<rect x="14" y="{ROW[0] - 29}" width="720" height="58" rx="12" fill="none" stroke="{O}" stroke-width="3" '
                    f'stroke-dasharray="8 5" {d.a(st)}/>' + body)
        s += f'<g {d.show(pc(t0), pc(t1))}>' + body + rows(k, cand) + top + "</g>"
    # 마지막 장면 · 셋째 토큰 후보를 다시 보여 줌 (뽑힌 758 · 막대가 가장 긴 458)
    s += (f'<g {d.show(pc(17))}>' + rows(2, steps[2][0], {
        0: ("#C9E7CC", "#F1F8F2", OK, "실제 값", OK),
        1: (R, "#FDECEC", R, "뽑힘 · 틀림", R)}) + "</g>")

    # 오른쪽 · 계산 도구
    s += (f'<g {d.show(pc(17.6))}><rect x="772" y="110" width="388" height="310" rx="16" fill="#F1F8F2" stroke="{OK}" stroke-width="2.5"/>'
          + _t(792, 142, "계산 도구 · 코드로 실제 계산", "tn", "start", f'style="font-size:17px;fill:{OK}"')
          + f'<rect x="792" y="172" width="348" height="58" rx="10" fill="{N}"/>'
          + _t(812, 201, f"{a} * {b}", "tm", "start", mono(24, W))
          + f'<path d="M966 240 V276" stroke="{OK}" stroke-width="3" marker-end="url(#{d.id("g")})"/></g>')
    s += (f'<g {d.show(pc(18.4))}>'
          + _t(966, 318, f'{g[0]},{g[1]},<tspan style="fill:{OK};text-decoration:underline">{g[2]}</tspan>,{g[3]}', "tm", "middle", mono(32, N))
          + _t(966, 372, "✓ 다시 해도 같은 답", "tn", "middle", f'style="font-size:16px;fill:{OK}"') + "</g>")
    return d.svg(1160, 430, s)


CSS = """
  /* LLM · 읽고 쓰기 (v26l · 평택대 교안) */
  .v26lNs{display:grid; grid-template-columns:repeat(3,1fr); gap:14px; margin-bottom:16px;}
  .v26lN{display:grid; grid-template-columns:auto 1fr; column-gap:12px; align-items:center; background:#fff; border:2px solid #D9DDE3; border-radius:14px; padding:10px 16px;
    opacity:0; animation:v26lIn .6s var(--d) forwards;}
  .v26lN i{grid-row:span 2; font-style:normal; font-size:34px; font-weight:900; color:#F28C28; width:34px; text-align:center;}
  .v26lN b{font-size:20px; color:#16233A;}
  .v26lN small{font-size:15px; color:#3A4657;}
  .v26lH{display:flex; align-items:center; gap:14px; background:#16233A; color:#fff; border-radius:14px; padding:12px 22px; margin-bottom:16px; opacity:0; animation:v26lIn .6s var(--d) forwards;}
  .v26lH span{font-size:20px; font-weight:800; background:#2C4466; border-radius:8px; padding:6px 14px;}
  .v26lH b{font-size:28px; background:#F28C28; border-radius:10px; padding:6px 20px;}
  .v26lH i{width:30px; height:3px; background:#8FA3BC;}
  .v26lH em{font-style:normal; font-size:20px; color:#D6DEEA; margin-left:16px;}
  .v26lG{display:grid; grid-template-columns:1fr 1fr; gap:20px;}
  .v26lC{border-radius:14px; padding:18px 22px; border:2px solid #9FC5A8; background:#F4FBF6; opacity:0; animation:v26lIn .6s var(--d) forwards;}
  .v26lC.no{border-color:#E6B0AA; background:#FFFAFA;}
  .v26lC b{font-size:22px; color:#1E7B45;} .v26lC.no b{color:#A93226;}
  .v26lC ul{list-style:none; margin:12px 0 0; padding:0; display:flex; flex-direction:column; gap:10px;}
  .v26lC li{font-size:21px; font-weight:700; color:#16233A; opacity:0; animation:v26lIn .5s var(--d) forwards;}
  .v26lC.ok li:before{content:"✓ "; color:#1E7B45;} .v26lC.no li:before{content:"✕ "; color:#C0392B;}
  @keyframes v26lIn{from{opacity:0} to{opacity:1}}
  @media print{.v26lN,.v26lH,.v26lC,.v26lC li{opacity:1; animation:none}}
"""
