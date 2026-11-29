"""1장 배경 그림 — 프롬프트 엔지니어링 · 컨텍스트 엔지니어링이 왜 생겼나.

상자는 제자리 · 안의 내용만 차례로 나타남 (--d 지연 · 한 번 재생 후 멈춤). 접두어 b1.
- ask_diff(): 같은 업무 · 다른 질문 → 다른 답 (2022.11 ChatGPT 이후 · 질문 문장이 답을 좌우)
- prompt_parts(): 프롬프트 한 장을 역할 · 할 일 · 입력 · 형식 네 부분으로
- shown_only(): 모델은 보여 준 것만 안다 — 안 보여 줌 / 다 보여 줌 / 골라 보여 줌
숫자 · 날짜는 labs/meeting_agent 원본 회의록에서 (11/10 · 보안팀 미팅 기한은 정하지 않음).
"""


def _chat(head, q, ans, tag, ok, d0):
    return (f'<div class="b1c"><div class="hd">{head}</div>'
            f'<div class="q" style="--d:{d0}s">{q}</div>'
            f'<div class="a" style="--d:{d0 + .8:.1f}s">{ans}</div>'
            f'<div class="tg {"ok" if ok else "ng"}" style="--d:{d0 + 1.8:.1f}s">{tag}</div></div>')


def ask_diff():
    left = _chat("질문 한 줄", "「회의록 정리해 줘」",
                 "<p>이번 회의의 주요 논의는 인증 방식, 프로모션, 메일 문제. "
                 "먼저 인증과 관련해서는 이탈률이 높다는 의견이 나왔고, 보안팀 의견도 …</p>",
                 "줄글 · 할 일이 안 보임 · 매번 형식이 다름", False, .3)
    right = _chat("역할 · 형식을 넣은 질문", "「너는 회의록 정리 담당이다. 할 일만 뽑아 담당 · 기한 표로」",
                  '<table><tr><th>할 일</th><th>담당</th><th>기한</th></tr>'
                  '<tr><td>보안팀 미팅 잡기</td><td>준호</td><td>미정</td></tr>'
                  '<tr><td>메일 서버 수정 배포</td><td>정우</td><td>11/12</td></tr></table>',
                  "원하는 형식 · 같은 질문이면 같은 모양", True, 2.6)
    return f'<div class="b1w">{left}{right}</div>'


def prompt_parts():
    parts = [("역할", "너는 회의록 정리 담당이다.", "r", .4), ("할 일", "아래 회의록에서 할 일만 뽑아", "t", 1.2),
             ("입력", "(회의록 본문을 여기에 붙여 넣기)", "i", 2.0), ("형식", "담당 · 기한 · 할 일 표로 정리해 줘.", "f", 2.8)]
    body = "".join(f'<div class="ln {c}" style="--d:{d}s"><b>{k}</b><span>{t}</span></div>' for k, t, c, d in parts)
    return (f'<div class="b1p"><div class="hd">채팅창에 보내는 프롬프트 한 장</div>{body}</div>'
            '<div class="b1pn" style="--d:3.8s">손대는 곳 · 질문 문장 하나 · 효과는 이번 답 한 번</div>')


def _win(head, blocks, ans, tag, ok, d0, over=False):
    bl = "".join(f'<i class="{c}" style="--d:{d0 + .25 * k:.2f}s">{t}</i>' for k, (t, c) in enumerate(blocks))
    lim = '<em class="lim">한도</em>' if over else ""
    return (f'<div class="b1x"><div class="hd">{head}</div><div class="win{" over" if over else ""}">'
            f'<small>컨텍스트 창 · 모델이 읽는 것</small>{bl}{lim}</div>'
            f'<div class="a" style="--d:{d0 + 1.6:.1f}s">{ans}</div>'
            f'<div class="tg {"ok" if ok else "ng"}" style="--d:{d0 + 2.2:.1f}s">{tag}</div></div>')


def shown_only():
    """같은 질문 · 자료 유무만 다름 — 회의록 없이 물으면 날짜를 지어냄 / 회의록을 붙이면 「기한 미정」과 근거.
    근거: labs/meeting_agent 11/10 회의록 「준호님이 보안팀 미팅 잡기로. (언제까지인지 정하지 않음)」 · 다음 회의 11/17."""
    q = "「보안팀 미팅 언제까지야?」"
    left = _chat("회의록 없이", q, "<p>「다음 회의인 11/17 까지」</p>",
                 "회의록을 본 적 없음 · 날짜를 지어냄", False, .3)
    right = _chat("회의록을 붙여서", '<span class="att">첨부 · 2026-11-10_주간회의.md</span>' + q,
                  "<p>「기한 미정 · 회의록에 「언제까지인지 정하지 않음」」</p>",
                  "회의록 문장을 근거로 답함", True, 2.6)
    return f'<div class="b1w">{left}{right}</div>'


CSS = """
  /* 1장 배경 · 같은 업무 다른 질문 (b1w · b1c) */
  .b1w{display:grid; grid-template-columns:1fr 1fr; gap:26px; margin-top:6px;}
  .b1c,.b1x{border:2px solid #D9DDE3; border-radius:16px; background:#fff; padding:16px 18px; display:flex; flex-direction:column; gap:10px;}
  .b1c .hd,.b1x .hd{font-size:17px; font-weight:800; color:#5A6B80;}
  .b1c .q{align-self:flex-end; max-width:92%; background:#16233A; color:#fff; font-size:17px; font-weight:700; padding:10px 14px; border-radius:14px 14px 4px 14px;}
  .b1c .a{background:#F4F6F9; border-radius:14px 14px 14px 4px; padding:12px 14px; font-size:15.5px; color:#16233A; min-height:112px;}
  .b1c .a p{margin:0; line-height:1.6;}
  .b1c table{border-collapse:collapse; width:100%; font-size:15px;} .b1c th,.b1c td{border-bottom:1px solid #D9DDE3; padding:5px 8px; text-align:left;}
  .b1c th{color:#5A6B80;}
  .b1c .q .att{display:block; font-size:13px; font-weight:700; color:#C9D3E0; margin-bottom:4px;}
  .b1c .a p{font-size:18px; font-weight:700;}
  .b1c .tg,.b1x .tg{font-size:15.5px; font-weight:800; padding:7px 12px; border-radius:8px; border-left:5px solid;}
  .tg.ng{background:#FDECEA; color:#C0392B; border-color:#C0392B;} .tg.ok{background:#E6F4EC; color:#1E7B45; border-color:#2E8B57;}
  .b1c .q,.b1c .a,.b1c .tg,.b1x .win i,.b1x .a,.b1x .tg,.b1x .lim,.b1p .ln,.b1pn{opacity:0; animation:b1in .45s var(--d) forwards;}
  @keyframes b1in{to{opacity:1}}
  /* 1장 · 프롬프트 네 부분 (b1p) */
  .b1p{border:2px solid #16233A; border-radius:16px; overflow:hidden; background:#fff; max-width:900px; margin:14px auto 0;}
  .b1p .hd{background:#16233A; color:#fff; font-size:16px; font-weight:800; padding:10px 18px;}
  .b1p .ln{display:grid; grid-template-columns:120px 1fr; align-items:center; border-top:1px solid #E3E7EC; padding:14px 18px; gap:16px;}
  .b1p .ln b{font-size:17px; text-align:center; border-radius:8px; padding:6px 0; color:#fff;}
  .b1p .ln span{font-size:21px; font-weight:700; color:#16233A;}
  .b1p .r b{background:#4A86E8;} .b1p .t b{background:#F28C28;} .b1p .i b{background:#8A94A3;} .b1p .f b{background:#2E8B57;}
  .b1pn{text-align:center; font-size:17px; font-weight:700; color:#5A6B80; margin-top:16px;}
  /* 1장 배경 · 보여 준 것만 안다 (b1v · b1x) */
  .b1v{display:grid; grid-template-columns:repeat(3,1fr); gap:20px; margin-top:4px;}
  .b1x .win{position:relative; border:2px dashed #16233A; border-radius:12px; background:#FBFCFE; padding:8px 10px; height:178px;
    display:flex; flex-direction:column; gap:5px; overflow:hidden;}
  .b1x .win small{font-size:12.5px; color:#5A6B80; font-weight:700;}
  .b1x .win i{font-style:normal; font-size:14px; font-weight:700; border-radius:7px; padding:4px 9px; flex:none;}
  .b1x .win i.q{background:#EEF4FD; border:1.5px solid #4A86E8; color:#1F3A9F;}
  .b1x .win i.m{background:#EAF5EB; border:1.5px solid #2E8B57; color:#1E7B45;}
  .b1x .win i.r{background:#FFF3E6; border:1.5px solid #F28C28; color:#B85A00;}
  .b1x .win.over{border-color:#C0392B;}
  .b1x .win .lim{position:absolute; left:0; right:0; bottom:0; height:30px; background:linear-gradient(transparent,#FDECEA); border-top:2px solid #C0392B;
    font-style:normal; font-size:12.5px; font-weight:800; color:#C0392B; text-align:right; padding:8px 10px 0; --d:4.6s;}
  .b1x .a{background:#F4F6F9; border-radius:10px; padding:10px 12px; font-size:15px; font-weight:700; color:#16233A; min-height:46px;}
  @media print{.b1c .q,.b1c .a,.b1c .tg,.b1x .win i,.b1x .a,.b1x .tg,.b1x .lim,.b1p .ln,.b1pn{opacity:1; animation:none}}
"""


def agent_loop():
    """에이전트 루프 — 모델 판단 → 도구 실행 → 결과를 컨텍스트에 붙임 → 다시 판단. 상자는 제자리 · 지금 단계만 주황 테두리.
    오른쪽 턴 기록이 같은 때 한 칸씩 채워짐 (회의록 예 · Glob → Read → Write → 답). 14초 · 한 번 · 끝 장면 = 답 상자 초록.
    참고: Claude Code 문서 「How Claude Code works」 (도구 결과가 다음 판단의 재료 · 도구가 필요 없으면 답)."""
    from anim import K, N, O, OK, W, _D, _t
    D = 14
    d = _D("b1l", D)
    pc = lambda t: t / D * 100  # noqa: E731
    MO = "#FFF3E6"
    nodes = {"판단": (150, 24, "모델 판단", "다음 행동 고르기", MO, O, "tt"),
             "실행": (300, 262, "도구 실행", "하네스 · 파일 · 명령", K, K, "tw"),
             "붙임": (0, 262, "결과 붙이기", "하네스 · 컨텍스트에 추가", K, K, "tw")}
    s = ""
    for key, (x, y, h, sub, fill, st, cls) in nodes.items():
        sc = "ts" if cls == "tt" else "tw"
        s += (f'<rect x="{x}" y="{y}" width="200" height="82" rx="16" fill="{fill}" stroke="{st}" stroke-width="3"/>'
              + _t(x + 100, y + 32, h, cls, extra='style="font-size:20px"')
              + _t(x + 100, y + 58, sub, sc, extra=f'style="font-size:13.5px{";fill:#C9D3E0" if sc == "tw" else ""}"'))
    # 고리 화살표 · 끝 화살표 (처음부터 그대로)
    s += (f'<path d="M330 108 Q380 180 392 256" fill="none" stroke="{O}" stroke-width="3.5" marker-end="url(#{d.id("o")})"/>'
          + _t(400, 170, "도구 필요", "to", "start", 'style="font-size:14px"')
          + f'<path d="M296 303 H206" stroke="{K}" stroke-width="3.5" marker-end="url(#{d.id("k")})"/>'
          + f'<path d="M100 258 Q112 180 166 112" fill="none" stroke="{OK}" stroke-width="3.5" marker-end="url(#{d.id("g")})"/>'
          + _t(58, 170, "다시 판단", "tn", "start", f'style="font-size:14px;fill:{OK}"')
          + f'<path d="M354 65 H426" stroke="{N}" stroke-width="3.5" marker-end="url(#{d.id("k")})"/>'
          + _t(390, 48, "도구 불필요", "tn", extra='style="font-size:13px"')
          + f'<rect x="432" y="30" width="96" height="70" rx="14" fill="{W}" stroke="{N}" stroke-width="2.5"/>'
          + _t(480, 65, "답", "tt", extra='style="font-size:19px"')
          + f'<rect x="170" y="160" width="160" height="44" rx="22" fill="{N}"/>'
          + _t(250, 182, "「회의록 정리해 줘」", "tw", extra='style="font-size:14px"'))
    # 지금 단계 표시 — 테두리만 켜졌다 꺼짐
    turns = [0.6 + 3.3 * k for k in range(3)]
    for t0 in turns:
        for j, key in enumerate(("판단", "실행", "붙임")):
            x, y = nodes[key][:2]
            s += (f'<rect x="{x - 6}" y="{y - 6}" width="212" height="94" rx="20" fill="none" stroke="{O}" stroke-width="5" '
                  f'{d.show(pc(t0 + 1.1 * j), pc(t0 + 1.1 * (j + 1)) - 3)}/>')
    t4 = 0.6 + 3.3 * 3
    x, y = nodes["판단"][:2]
    s += f'<rect x="{x - 6}" y="{y - 6}" width="212" height="94" rx="20" fill="none" stroke="{O}" stroke-width="5" {d.show(pc(t4), pc(t4 + 1.1) - 3)}/>'
    s += (f'<g {d.show(pc(t4 + 1.1))}><rect x="432" y="30" width="96" height="70" rx="14" fill="#E8F5E9" stroke="{OK}" stroke-width="3.5"/>'
          + _t(480, 65, "답", "tt", extra=f'style="font-size:19px;fill:{OK}"') + "</g>")
    ring = d.svg(540, 360, s).replace('max-height:470px', 'max-height:400px')
    rows = [("회의록부터 찾기", "Glob 원본/*.md", "파일 3개"),
            ("11/10 본문 읽기", "Read 11-10 회의록", "회의록 본문"),
            ("할 일 표 저장", "Write out/11-10_정리.md", "저장됨"),
            ("할 일 다 모음", "—", "답 → 사용자")]
    tr = ""
    for k, (a, b, c) in enumerate(rows):
        t0 = 0.6 + 3.3 * k
        tr += (f'<tr><th style="--d:{t0:.1f}s">{k + 1}</th><td style="--d:{t0:.1f}s">{a}</td>'
               f'<td class="m" style="--d:{t0 + 1.1:.1f}s">{b}</td><td style="--d:{t0 + 2.2 if k < 3 else t0 + 1.1:.1f}s">{c}</td></tr>')
    log = ('<div class="b1lg"><table><tr><th>턴</th><th>모델 판단</th><th>도구 실행</th><th>붙은 결과</th></tr>'
           + tr + '</table><p>결과가 쌓일수록 다음 판단이 바뀜 · 도구가 필요 없으면 루프 끝</p></div>')
    return f'<div class="b1lw">{ring}{log}</div>'


CSS += """
  /* 1장 · 에이전트 루프 (b1lw) */
  .b1lw{display:grid; grid-template-columns:540px 1fr; gap:28px; align-items:center; margin-top:10px;}
  .b1lg table{border-collapse:collapse; width:100%; font-size:15.5px;}
  .b1lg th,.b1lg td{border-bottom:1px solid #D9DDE3; padding:10px 8px; text-align:left; color:#16233A;}
  .b1lg tr:first-child th{color:#5A6B80; font-size:14px;}
  .b1lg tr:not(:first-child) th{color:#E07A12; font-size:18px;}
  .b1lg td.m{font-family:var(--mono,monospace); font-size:14px; color:#1F3A5F;}
  .b1lg tr:not(:first-child) th,.b1lg tr:not(:first-child) td,.b1lg p{opacity:0; animation:b1in .4s var(--d) forwards;}
  .b1lg p{--d:12s; font-size:15px; font-weight:700; color:#5A6B80; margin:14px 0 0;}
  @media print{.b1lg tr th,.b1lg tr td,.b1lg p{opacity:1; animation:none}}
"""


def kv_memory():
    """컨텍스트와 메모리 — GPU 메모리 필요량 막대 세 줄이 차례로 자람(제자리). 남색 = 모델 가중치(고정) · 주황 = KV 캐시.
    KV 캐시 = 2 × 층 × KV 헤드 × 헤드 크기 × 컨텍스트 길이 × 동시 요청 × 2바이트 (TrendForce 2026.7.7 식).
    계산 예 모델: 70B급 · 80층 · KV 헤드 8 · 헤드 크기 128 · FP16 · 가중치 140GB. 12초 · 한 번."""
    from anim import K, N, O, S, W, _D, _t
    D = 12
    d = _D("b1k", D)
    pc = lambda t: t / D * 100  # noqa: E731
    L, H, Dh = 80, 8, 128
    WGT = 140
    rows = [("컨텍스트 3만 2천 토큰 · 요청 1개", 32000, 1, .6), ("컨텍스트 12만 8천 토큰 · 요청 1개", 128000, 1, 3.4),
            ("컨텍스트 12만 8천 토큰 · 동시 요청 8개", 128000, 8, 6.2)]
    X0, W0 = 330, 780
    tot_max = WGT + 2 * L * H * Dh * 128000 * 8 * 2 / 1e9
    sc = W0 / tot_max
    s = (_t(0, 20, "GPU 메모리 필요량 · 계산 예", "tn", "start", 'style="font-size:16px"')
         + _t(1150, 20, "70B급 모델 · FP16", "ts", "end", 'style="font-size:13.5px"'))
    for i, (lab, ctx, bat, t) in enumerate(rows):
        y = 50 + i * 88
        kv = 2 * L * H * Dh * ctx * bat * 2 / 1e9
        ww, wk = WGT * sc, kv * sc
        s += f'<g {d.show(pc(t))}>' + _t(0, y + 26, lab, "tn", "start", 'style="font-size:16px"') + "</g>"
        s += f'<rect x="{X0}" y="{y}" width="{W0}" height="52" rx="8" fill="#F4F6F9"/>'
        s += (f'<rect x="{X0}" y="{y}" height="52" rx="8" fill="{N}" '
              + d.a([(0, "width:0px"), (pc(t), "width:0px"), (pc(t + .6), f"width:{ww:.0f}px"), (100, f"width:{ww:.0f}px")]) + "/>")
        s += f'<g {d.show(pc(t + .5))}>' + _t(X0 + ww / 2, y + 26, "가중치 140GB", "tw", extra='style="font-size:14px"') + "</g>"
        s += (f'<rect x="{X0 + ww:.0f}" y="{y}" height="52" rx="8" fill="{O}" '
              + d.a([(0, "width:0px"), (pc(t + .8), "width:0px"), (pc(t + 2.2), f"width:{wk:.0f}px"), (100, f"width:{wk:.0f}px")]) + "/>")
        inside = wk > 200
        lx = X0 + ww + wk - 16 if inside else X0 + ww + wk + 10
        s += (f'<g {d.show(pc(t + 2.2))}>' + _t(lx, y + 26, f"KV 캐시 {kv:.0f}GB", "to", "end" if inside else "start",
                                               f'style="font-size:15px{";fill:#fff" if inside else ""}"') + "</g>")
    s += (f'<g {d.show(pc(8.6))}><rect x="0" y="318" width="1150" height="42" rx="21" fill="{N}"/>'
          + _t(575, 339, "KV 캐시 = 모델이 읽은 글의 중간 계산 · 컨텍스트 길이 × 동시 요청 수에 비례", "tw", extra='style="font-size:16px"') + "</g>")
    s += (f'<g {d.show(pc(9.6))}><rect x="0" y="372" width="1150" height="52" rx="14" fill="#FFF3E6" stroke="{O}" stroke-width="2.5"/>'
          + _t(24, 398, "2026 상반기 KV 캐시 수요 급증 → 메모리 공급 부족", "tn", "start", 'style="font-size:17px"')
          + _t(1126, 398, "4Q26 일반 DRAM 계약가 +10~15% (전 분기 대비 · 전망)", "to", "end", 'style="font-size:18px"') + "</g>")
    return d.svg(1160, 430, s)


def memory_chain():
    """컨텍스트 → 메모리값 — 네 칸이 차례로 켜지고 끝에 큰 숫자. 아래 줄은 대응(압축 · SSD 로 내리기 · 골라 넣기).
    출처: TrendForce 2026.7.7 · 7.21 · 9.30."""
    steps = [("에이전트 루프", "긴 컨텍스트로 수십 번 반복", .3), ("KV 캐시 수요 급증", "2026 상반기", 1.1),
             ("메모리 공급 제약과 충돌", "AI 서버 · 에이전틱 AI 서버", 1.9)]
    c = "".join(f'<div class="st" style="--d:{t}s"><b>{h}</b><span>{x}</span></div><i style="--d:{t + .4:.1f}s">→</i>' for h, x, t in steps)
    big = ('<div class="bg" style="--d:2.7s"><small>4Q26 일반 DRAM 계약가</small><b>+10~15%</b><span>전 분기 대비 · 전망</span></div>')
    fix = "".join(f'<span style="--d:{3.6 + .3 * k:.1f}s"><b>{a}</b>{b}</span>' for k, (a, b) in enumerate([
        ("압축", "KV 캐시 줄이기 · NVIDIA KVTC · Google TurboQuant"), ("내리기", "덜 쓰는 캐시를 CXL · SSD 로"),
        ("골라 넣기", "컨텍스트 엔지니어링 · 필요한 것만")]))
    return f'<div class="b1m"><div class="row">{c}{big}</div><div class="fx"><em style="--d:3.3s">대응</em>{fix}</div></div>'


CSS += """
  /* 1장 · 컨텍스트 → 메모리값 (b1m) */
  .b1m .row{display:grid; grid-template-columns:1fr 34px 1fr 34px 1fr 34px 1.1fr; align-items:stretch; margin-top:18px;}
  .b1m .st{background:#fff; border:2px solid #1F3A5F; border-radius:16px; padding:22px 16px; text-align:center; display:flex; flex-direction:column; gap:8px; justify-content:center;}
  .b1m .st b{font-size:21px; color:#16233A;} .b1m .st span{font-size:15px; color:#5A6B80;}
  .b1m .row i{font-style:normal; font-size:26px; font-weight:900; color:#F28C28; align-self:center; text-align:center;}
  .b1m .bg{background:#FFF3E6; border:3px solid #F28C28; border-radius:16px; padding:18px; text-align:center; display:flex; flex-direction:column; justify-content:center;}
  .b1m .bg small{font-size:15px; font-weight:700; color:#B85A00;} .b1m .bg b{font-size:46px; color:#E07A12; line-height:1.15;} .b1m .bg span{font-size:14px; color:#5A6B80;}
  .b1m .fx{display:grid; grid-template-columns:70px repeat(3,1fr); gap:14px; margin-top:28px; align-items:stretch;}
  .b1m .fx em{font-style:normal; font-size:17px; font-weight:800; color:#fff; background:#16233A; border-radius:12px; display:flex; align-items:center; justify-content:center;}
  .b1m .fx span{background:#F4F6F9; border-radius:12px; padding:14px 16px; font-size:15px; color:#16233A; display:flex; flex-direction:column; gap:4px;}
  .b1m .fx span b{font-size:18px;} .b1m .fx span:last-child{background:#E6F4EC; border:2px solid #2E8B57;}
  .b1m .st,.b1m .row i,.b1m .bg,.b1m .fx em,.b1m .fx span{opacity:0; animation:b1in .45s var(--d) forwards;}
  @media print{.b1m .st,.b1m .row i,.b1m .bg,.b1m .fx em,.b1m .fx span{opacity:1; animation:none}}
"""


def turn_reread():
    """대화와 컨텍스트 — 턴마다 ① 요청이 대화창 · 컨텍스트에 붙음 ② 모델이 컨텍스트를 처음부터 끝까지 다시 읽음(주황 훑기)
    ③ 답이 양쪽에 붙음. 3턴의 「그거」는 앞 턴 기록을 읽어야 풀림. 상자는 제자리 · 칸이 하나씩 쌓임. 16초 · 한 번.
    참고: Claude Code 문서 Best practices (요청마다 대화 전체를 보냄) · 평택대 교안 ctx_why 의 「처음부터 다시 읽음」 훑기."""
    from anim import K, N, O, OK, S, W, _D, _t
    D = 16
    d = _D("b1t", D)
    pc = lambda t: t / D * 100  # noqa: E731
    BL, GR = "#EEF4FD", "#F4F6F9"
    turns = [("「11/10 회의록 정리해 줘」 + 회의록 첨부", "할 일 2 · 기한 미정 1 표", 58),
             ("「준호 할 일만 다시」", "보안팀 미팅 잡기 · 기한 미정", 34),
             ("「그거 슬랙 초안으로」", "준호 · 보안팀 미팅 · 기한 미정 세 줄", 34)]
    # 틀 — 대화창 · 모델 · 컨텍스트 창
    s = (_t(0, 16, "대화창 · 사람이 보는 것", "tn", "start", 'style="font-size:15px"')
         + f'<rect x="0" y="30" width="470" height="392" rx="14" fill="{W}" stroke="#D9DDE3" stroke-width="2"/>'
         + _t(820, 16, "컨텍스트 창 · 모델이 매번 읽는 것", "tn", "middle", 'style="font-size:15px"')
         + f'<rect x="640" y="30" width="360" height="392" rx="14" fill="#FBFCFE" stroke="{N}" stroke-width="2.5" stroke-dasharray="9 6"/>'
         + f'<circle cx="560" cy="200" r="44" fill="{N}"/>' + _t(560, 200, "LLM", "tw", extra='style="font-size:19px"'))
    s += (f'<rect x="652" y="42" width="336" height="30" rx="7" fill="#E8EEFF" stroke="#4A86E8" stroke-width="1.8"/>'
          + _t(664, 57, "지시 · 너는 회의록 정리 담당", "tn", "start", 'style="font-size:13.5px"'))
    cy, chat_y = 78, 44
    for k, (q, a, qh) in enumerate(turns):
        t = 0.6 + 5 * k
        # ① 요청
        s += (f'<g {d.show(pc(t))}><rect x="130" y="{chat_y}" width="326" height="40" rx="12" fill="{N}"/>'
              + _t(444, chat_y + 20, q, "tw", "end", 'style="font-size:13.5px"') + "</g>")
        s += (f'<g {d.show(pc(t))}><rect x="652" y="{cy}" width="336" height="{qh}" rx="7" fill="{BL}" stroke="#4A86E8" stroke-width="1.8"/>'
              + _t(664, cy + qh / 2, f"사람 {k + 1} · {q.split('」')[0]}」" + (" + 회의록 본문" if k == 0 else ""), "tn", "start", 'style="font-size:13px"')
              + "</g>")
        cy += qh + 6
        # ② 처음부터 다시 읽기 — 주황 훑기 (지시부터 지금 칸까지)
        h = cy - 42
        s += (f'<rect x="646" y="38" width="348" rx="9" fill="{O}" fill-opacity=".22" stroke="{O}" stroke-width="2" '
              + d.a([(0, "height:0px;opacity:0"), (pc(t + .7), "height:0px;opacity:1"), (pc(t + 2.1), f"height:{h}px;opacity:1"),
                     (pc(t + 2.6), f"height:{h}px;opacity:0"), (100, f"height:{h}px;opacity:0")]) + "/>")
        s += f'<g {d.show(pc(t + .7), pc(t + 2.6))}>' + _t(820, 412 if cy < 380 else 30, f"{k + 1}번째 · 처음부터 전부 읽음", "to", extra='style="font-size:14px"') + "</g>"
        s += f'<circle cx="560" cy="200" r="50" fill="none" stroke="{O}" stroke-width="5" {d.show(pc(t + 1.6), pc(t + 2.8))}/>'
        s += f'<path d="M636 200 H608" stroke="{O}" stroke-width="3" marker-end="url(#{d.id("o")})" {d.show(pc(t + .7), pc(t + 2.8))}/>'
        # ③ 답
        ty = chat_y + 48
        s += (f'<g {d.show(pc(t + 2.8))}><rect x="14" y="{ty}" width="326" height="40" rx="12" fill="{GR}" stroke="#C9CFD8" stroke-width="1.5"/>'
              + _t(26, ty + 20, a, "tn", "start", 'style="font-size:13.5px"') + "</g>")
        s += (f'<g {d.show(pc(t + 2.8))}><rect x="652" y="{cy}" width="336" height="30" rx="7" fill="{GR}" stroke="#8A94A3" stroke-width="1.8"/>'
              + _t(664, cy + 15, f"답 {k + 1} · {a}", "tn", "start", 'style="font-size:13px"') + "</g>")
        cy += 36
        chat_y += 124
    s += (f'<g {d.show(pc(15.2))}><rect x="1012" y="150" width="148" height="100" rx="12" fill="#FFF3E6" stroke="{O}" stroke-width="2"/>'
          + _t(1086, 182, "3턴의 「그거」", "tn", extra='style="font-size:14px"')
          + _t(1086, 206, "= 앞 턴 기록을", "ts", extra='style="font-size:13px"') + _t(1086, 226, "다시 읽어서 앎", "ts", extra='style="font-size:13px"') + "</g>")
    return d.svg(1160, 430, s)


def chat_agent():
    """채팅과 에이전트 — 같은 요청 · 같은 네 단계를 좌우로 나란히. 채팅은 단계마다 사람 손(빨강) · 에이전트는 도구(초록).
    줄마다 양쪽이 동시에 켜짐. 끝 줄 = 결과. 참고: Claude Code 문서 「How Claude Code works」."""
    rows = [("파일 찾기", "회의록 폴더를 사람이 엶", "Glob 원본/*.md"),
            ("내용 읽기", "복사 · 붙여 넣기", "Read 11-10 회의록"),
            ("표 만들기", "답을 보고 사람이 옮김", "모델이 표 작성"),
            ("저장", "사람이 파일로 저장", "Write out/11-10_정리.md")]
    body = ""
    for i, (step, c, a) in enumerate(rows):
        dd = .5 + .45 * i
        body += (f'<span class="c" style="--d:{dd:.2f}s"><i>사람</i>{c}</span><b style="--d:{dd:.2f}s">{step}</b>'
                 f'<span class="a" style="--d:{dd:.2f}s"><i>도구</i>{a}</span>')
    end = (f'<span class="c e" style="--d:2.4s">방법 안내만 · 일은 사람 손</span><b style="--d:2.4s">결과</b>'
           f'<span class="a e" style="--d:2.4s">out/11-10_정리.md 저장됨</span>')
    return ('<div class="b1ca"><div class="rq">「11/10 회의록 정리해 줘」</div>'
            '<div class="g"><em class="b1hc">채팅</em><em></em><em class="b1ha">에이전트</em>' + body + end + '</div></div>')


def ctx_limit():
    """컨텍스트만의 한계 — 자료를 다 넣어 줘도 요청 한 번에 한 단계. 다섯 단계마다 사람 요청이 하나씩 켜지고 끝에 「사람 요청 5번」."""
    steps = [("회의록 읽기", "「읽어 줘」"), ("할 일 뽑기", "「뽑아 줘」"), ("표로 저장", "「저장해 줘」"),
             ("원본 대조", "「맞는지 봐 줘」"), ("틀린 곳 고치기", "「고쳐 줘」")]
    c = "".join(f'<div class="s" style="--d:{.4 + .4 * i:.1f}s"><u>사람 요청 {i + 1}</u><small>{q}</small><b>{n}</b><em>멈춤</em></div>'
                for i, (n, q) in enumerate(steps))
    return ('<div class="b1cl"><div class="top">컨텍스트 · 회의록 · 규칙 메모 · 정리 형식 모두 넣어 둠</div>'
            f'<div class="row">{c}</div><div class="end" style="--d:2.6s"><b>사람 요청 5번</b>'
            '<span>모델은 요청 한 번에 한 단계 · 다음 단계 · 확인은 사람이 다시 요청</span></div></div>')


CSS += """
  /* 1장 · 채팅과 에이전트 (b1ca) */
  .b1ca .rq{width:max-content; margin:4px auto 14px; background:#16233A; color:#fff; font-size:18px; font-weight:800; padding:10px 22px; border-radius:24px;}
  .b1ca .g{display:grid; grid-template-columns:1fr 150px 1fr; gap:10px 14px;}
  .b1ca em{font-style:normal; font-size:21px; font-weight:900; text-align:center;} .b1ca .b1hc{color:#C0392B;} .b1ca .b1ha{color:#1E7B45;}
  .b1ca b{display:flex; align-items:center; justify-content:center; font-size:17px; color:#5A6B80; opacity:0; animation:b1in .35s var(--d) forwards;}
  .b1ca span{display:flex; align-items:center; gap:12px; font-size:17px; font-weight:700; border-radius:12px; padding:12px 16px; opacity:0; animation:b1in .35s var(--d) forwards;}
  .b1ca span i{font-style:normal; font-size:13px; font-weight:800; color:#fff; border-radius:6px; padding:3px 8px;}
  .b1ca .c{background:#FDECEA; color:#16233A;} .b1ca .c i{background:#C0392B;}
  .b1ca .a{background:#E6F4EC; color:#16233A; font-family:var(--mono,monospace); font-size:16px;} .b1ca .a i{background:#2E8B57; font-family:inherit;}
  .b1ca .e{justify-content:center; font-size:18px; font-weight:900; border:2.5px solid; font-family:inherit;}
  .b1ca .c.e{border-color:#C0392B; color:#C0392B;} .b1ca .a.e{border-color:#2E8B57; color:#1E7B45;}
  /* 1장 · 컨텍스트만의 한계 (b1cl) */
  .b1cl .top{background:#EAF5EB; border:2px solid #2E8B57; color:#1E7B45; font-size:17px; font-weight:800; border-radius:12px; padding:10px 16px; text-align:center; margin:6px 0 18px;}
  .b1cl .row{display:grid; grid-template-columns:repeat(5,1fr); gap:14px;}
  .b1cl .s{display:flex; flex-direction:column; align-items:center; gap:6px; opacity:0; animation:b1in .35s var(--d) forwards;}
  .b1cl .s u{text-decoration:none; background:#EEF4FD; border:1.5px solid #4A86E8; color:#1F3A9F; font-size:14px; font-weight:800; border-radius:8px; padding:4px 10px;}
  .b1cl .s small{font-size:14px; color:#5A6B80;}
  .b1cl .s b{width:100%; text-align:center; background:#1F3A5F; color:#fff; font-size:18px; border-radius:12px; padding:20px 6px;}
  .b1cl .s em{font-style:normal; font-size:14px; font-weight:800; color:#C0392B;}
  .b1cl .end{display:flex; align-items:center; gap:18px; margin-top:22px; background:#FDECEA; border:2.5px solid #C0392B; border-radius:14px; padding:14px 22px; opacity:0; animation:b1in .4s var(--d) forwards;}
  .b1cl .end b{font-size:26px; color:#C0392B; white-space:nowrap;} .b1cl .end span{font-size:17px; font-weight:700; color:#16233A;}
  @media print{.b1ca b,.b1ca span,.b1cl .s,.b1cl .end{opacity:1; animation:none}}
"""


def prompt_limit():
    """프롬프트만의 한계 — 회의 세 번 × 다섯 단계. 줄마다 칸이 차례로 켜짐 · 사람 손(빨강) 4 · 모델(남색) 1.
    위 세 상자(노션 회의록 · 채팅창 · 내 파일)는 그대로 · 아래 표가 채워지고 끝에 「사람 손 12번」."""
    tops = [("노션 회의록", "11/3 · 11/5 · 11/10"), ("채팅창", "붙여 넣은 글 + 질문"), ("내 파일", "할 일 표 · 사람이 저장")]
    top = "".join(f'<div class="tp"><b>{a}</b><span>{b}</span></div>' + ('<i>⇢</i>' if k < 2 else '') for k, (a, b) in enumerate(tops))
    steps = [("회의록 열기", 1), ("복사 · 붙여 넣기", 1), ("형식 다시 설명", 1), ("답 받기", 0), ("표 옮겨 저장", 1)]
    head = "<em></em>" + "".join(f"<em>{n}</em>" for n, _ in steps) + "<em></em>"
    body = ""
    for r, day in enumerate(("11/3 회의", "11/5 회의", "11/10 회의")):
        t0 = .4 + r * 1.1
        body += f'<b style="--d:{t0:.1f}s">{day}</b>'
        for k, (n, h) in enumerate(steps):
            body += f'<span class="{"h" if h else "m"}" style="--d:{t0 + .18 * (k + 1):.2f}s">{"사람" if h else "모델"}</span>'
        body += f'<strong style="--d:{t0 + 1.0:.1f}s">사람 손 {4 * (r + 1)}번</strong>'
    return (f'<div class="b1pl"><div class="tops">{top}</div><div class="gr">{head}{body}</div>'
            '<div class="end" style="--d:3.8s">회의가 늘어도 같은 손일 · 형식 설명도 매번 다시</div></div>')


def agent_rise():
    """에이전트가 가능해진 이유 — 세 줄기(모델 · 컨텍스트 창 · 도구 연결)가 차례로 켜지고 아래 한 칸으로 모임.
    숫자는 1장 METR 장 · posco-dx 「주요 3사 컨텍스트 창 크기」 와 같은 출처."""
    cols = [("모델이 좋아짐", "혼자 끝낼 수 있는 작업 길이가 계속 늘어남", "METR 작업 길이 · 다음 장"),
            ("컨텍스트 창이 커짐", "3사 모두 약 100만 토큰 · 책 2~3권", "회의록 · 파일 · 도구 결과를 한 번에"),
            ("도구 연결이 표준이 됨", "2023.06 도구 호출 → 2024.11 MCP", "파일 · 노션 · Gmail 을 같은 방식으로")]
    c = "".join(f'<div class="cl" style="--d:{.3 + .6 * i:.1f}s"><b>{a}</b><span>{b}</span><small>{x}</small></div>'
                for i, (a, b, x) in enumerate(cols))
    return (f'<div class="b1ar"><div class="cols">{c}</div><div class="join" style="--d:2.2s">↓ ↓ ↓</div>'
            '<div class="res" style="--d:2.4s"><b>에이전트</b><span>목표만 주면 스스로 판단 · 도구 사용 · 결과를 보고 반복</span></div></div>')


def agent_limit():
    """하네스가 필요해진 이유 — 도구 호출 20칸이 차례로 차고, 사람 눈은 처음(지시) · 끝(보고)에만.
    중간에 문제 세 개가 그 자리에서 빨갛게 켜짐. 아래 띠 = 하네스 엔지니어링. 사고 예는 회의록 실습의 실제 함정."""
    from anim import K, N, O, OK, R, S, W, _D, _t
    D = 9
    d = _D("b1al", D)
    pc = lambda t: t / D * 100  # noqa: E731
    n, X0, CW, Y = 20, 150, 44, 150
    s = (f'<rect x="0" y="{Y - 6}" width="130" height="52" rx="12" fill="{N}"/>' + _t(65, Y + 20, "사람 · 지시", "tw", extra='style="font-size:15px"')
         + f'<rect x="{X0 + n * CW + 12}" y="{Y - 6}" width="130" height="52" rx="12" fill="{N}"/>'
         + _t(X0 + n * CW + 77, Y + 20, "사람 · 보고 받음", "tw", extra='style="font-size:15px"'))
    for i in range(n):
        x = X0 + i * CW
        s += f'<rect x="{x}" y="{Y}" width="{CW - 6}" height="40" rx="7" fill="#F4F6F9" stroke="#D9DDE3" stroke-width="1.5"/>'
        s += f'<rect x="{x}" y="{Y}" width="{CW - 6}" height="40" rx="7" fill="{K}" {d.show(pc(.4 + i * .22))}/>'
    s += (f'<path d="M{X0} {Y + 58} V{Y + 68} H{X0 + n * CW - 6} V{Y + 58}" fill="none" stroke="{S}" stroke-width="2"/>'
          + _t(X0 + n * CW / 2, Y + 88, "도구 호출 수십 번 · 사람은 안 봄", "tn", extra=f'style="fill:{S};font-size:15px"'))
    s += _t(X0 + n * CW / 2, Y - 30, "에이전트가 일하는 동안", "tn", extra='style="font-size:15px"')
    probs = [(6, "규칙을 놓침", "대화가 길어져 「원본은 고치지 마」 잊음", 1.8), (13, "위험한 실행", "원본 회의록 오타를 고쳐 덮어씀", 3.4),
             (19, "덜 된 결과", "원본 대조 없이 「다 했다」", 4.8)]
    for i, (k, h, sub, t) in enumerate(probs):
        x = X0 + k * CW
        bx = min(max(x - 120, 0), 1160 - 250)
        s += (f'<g {d.show(pc(t))}><rect x="{x}" y="{Y}" width="{CW - 6}" height="40" rx="7" fill="{R}"/>'
              f'<path d="M{x + 19} {Y + 108} V{Y + 128}" stroke="{R}" stroke-width="2.5"/>'
              f'<rect x="{bx}" y="{Y + 130}" width="250" height="64" rx="12" fill="#FDECEA" stroke="{R}" stroke-width="2"/>'
              + _t(bx + 14, Y + 152, h, "tn", "start", f'style="fill:{R};font-size:16px"') + _t(bx + 14, Y + 178, sub, "ts", "start", 'style="font-size:13px"') + "</g>")
    s += (f'<g {d.show(pc(6.4))}><rect x="0" y="{Y + 222}" width="1160" height="50" rx="25" fill="{O}"/>'
          + _t(580, Y + 247, "모델 밖에서 규칙 · 막기 · 확인을 설계 = 하네스 엔지니어링", "tw", extra='style="font-size:17px"') + "</g>")
    return d.svg(1160, 430, s)


CSS += """
  /* 1장 · 프롬프트만의 한계 (b1pl) */
  .b1pl .tops{display:grid; grid-template-columns:1fr 40px 1fr 40px 1fr; align-items:center; margin:4px 0 16px;}
  .b1pl .tp{border:2px solid #D9DDE3; border-radius:12px; background:#fff; padding:10px 14px; text-align:center;}
  .b1pl .tp b{display:block; font-size:17px; color:#16233A;} .b1pl .tp span{font-size:13.5px; color:#5A6B80;}
  .b1pl .tops i{font-style:normal; text-align:center; font-size:24px; color:#C0392B;}
  .b1pl .gr{display:grid; grid-template-columns:110px repeat(5,1fr) 130px; gap:8px 10px; align-items:center;}
  .b1pl .gr em{font-style:normal; font-size:14px; font-weight:800; color:#5A6B80; text-align:center;}
  .b1pl .gr b{font-size:16px; color:#16233A; opacity:0; animation:b1in .3s var(--d) forwards;}
  .b1pl .gr span{text-align:center; font-size:15px; font-weight:800; border-radius:10px; padding:11px 0; color:#fff; opacity:0; animation:b1in .3s var(--d) forwards;}
  .b1pl .gr span.h{background:#C0392B;} .b1pl .gr span.m{background:#1F3A5F;}
  .b1pl .gr strong{font-size:16px; color:#C0392B; opacity:0; animation:b1in .3s var(--d) forwards;}
  .b1pl .end{margin-top:16px; background:#FDECEA; border:2px solid #C0392B; border-radius:12px; padding:12px; text-align:center; font-size:18px; font-weight:800; color:#C0392B; opacity:0; animation:b1in .4s var(--d) forwards;}
  /* 1장 · 에이전트가 가능해진 이유 (b1ar) */
  .b1ar .cols{display:grid; grid-template-columns:repeat(3,1fr); gap:20px; margin-top:12px;}
  .b1ar .cl{border:2px solid #1F3A5F; border-top:8px solid #1F3A5F; border-radius:14px; background:#fff; padding:20px; display:flex; flex-direction:column; gap:10px; opacity:0; animation:b1in .4s var(--d) forwards;}
  .b1ar .cl b{font-size:22px; color:#16233A;} .b1ar .cl span{font-size:17px; font-weight:700; color:#1F3A5F;} .b1ar .cl small{font-size:14px; color:#5A6B80;}
  .b1ar .join{text-align:center; font-size:26px; font-weight:900; color:#F28C28; letter-spacing:150px; margin:8px 0; opacity:0; animation:b1in .3s var(--d) forwards;}
  .b1ar .res{display:flex; align-items:center; gap:22px; background:#FFF3E6; border:3px solid #F28C28; border-radius:16px; padding:18px 26px; opacity:0; animation:b1in .4s var(--d) forwards;}
  .b1ar .res b{font-size:28px; color:#E07A12;} .b1ar .res span{font-size:19px; font-weight:700; color:#16233A;}
  @media print{.b1pl .gr b,.b1pl .gr span,.b1pl .gr strong,.b1pl .end,.b1ar .cl,.b1ar .join,.b1ar .res{opacity:1; animation:none}}
"""


def chat_context():
    """대화와 컨텍스트 — 왼쪽 실제 채팅 앱 모양 · 오른쪽 컨텍스트 창(시스템 / 유저 / AI 줄).
    턴마다 유저 말이 양쪽에 붙고 → 컨텍스트 줄이 위에서부터 차례로 깜빡(처음부터 다시 읽음) → AI 답이 양쪽에 붙음.
    인라인 지연은 anim.SPEED 를 직접 곱함(build 의 --d 변환 대상 아님)."""
    from anim import SPEED
    sp = lambda x: f"{x * SPEED:.2f}s"  # noqa: E731
    turns = [("어제 회의록 올렸어. 할 일만 뽑아 줄래?", "2026-11-10_주간회의.md",
              "할 일은 두 개. 보안팀 미팅 잡기는 준호 님 · 기한 미정, 메일 서버 수정 배포는 정우 님 · 11/12까지."),
             ("준호 거만 다시 보여 줘", None, "준호 님은 보안팀 미팅 잡기 하나. 기한은 회의에서 안 정함."),
             ("그거 슬랙에 올릴 문장으로 써 줘", None, "슬랙 초안 · 준호 님, 보안팀 미팅 일정 잡아 주세요. 기한은 아직 미정.")]
    ctx = [("시스템", "회의록 정리를 돕는다", -1)]
    for k, (u, att, a) in enumerate(turns):
        ctx += [("유저", u + (f" + 첨부 {att} 본문" if att else ""), k), ("AI", a, k)]
    chat, lines = "", ""
    reads = [.4 + 3.4 * k + .5 for k in range(3)]          # 턴마다 다시 읽기 시작
    for k, (u, att, a) in enumerate(turns):
        t0 = .4 + 3.4 * k
        attc = f'<span class="att">{att}</span>' if att else ""
        chat += f'<div class="mu" style="animation-delay:{sp(t0)}">{attc}{u}</div>'
        chat += (f'<div class="ma" style="animation-delay:{sp(t0 + 2.0)}"><i>C</i><p>{a}</p></div>')
    for i, (who, txt, k) in enumerate(ctx):
        t_in = 0 if k < 0 else .4 + 3.4 * k + (0 if who == "유저" else 2.0)
        anims = [f"b1in .3s {sp(t_in)} forwards"]
        for r, tr in enumerate(reads):
            if (k < r) or (k == r and who != "AI"):       # 그 턴에 이미 있는 줄만 다시 읽음
                anims.append(f"b1fl {.5 * SPEED:.2f}s {sp(tr + .13 * i)}")
        cls = {"시스템": "s", "유저": "u", "AI": "a"}[who]
        lines += f'<div class="ln {cls}" style="animation:{", ".join(anims)}"><b>{who}:</b> {txt}</div>'
    glow = "".join(f'<span class="gl" style="animation-delay:{sp(tr)}"></span>' for tr in reads)
    return (f'<div class="b1cc"><div class="app"><div class="bar"><i>C</i><b>Claude</b></div><div class="msgs">{chat}</div>'
            f'<div class="inp"><span>메시지 입력</span><em>↑</em></div></div>'
            f'<div class="mid"><div class="llm">LLM{glow}</div><small>매번 처음부터<br/>전부 읽음</small></div>'
            f'<div class="cw"><div class="ch">컨텍스트 창 · 모델이 읽는 글</div>{lines}</div></div>')


CSS += """
  /* 1장 · 대화와 컨텍스트 (b1cc) — 채팅 앱 + 컨텍스트 줄 */
  .b1cc{display:grid; grid-template-columns:500px 110px 1fr; gap:16px; align-items:stretch; margin-top:4px;}
  .b1cc .app{border:1px solid #E2E5EA; border-radius:18px; background:#FAFAF8; display:flex; flex-direction:column; overflow:hidden; height:430px; box-shadow:0 6px 18px rgba(22,35,58,.08);}
  .b1cc .bar{display:flex; align-items:center; gap:10px; padding:11px 16px; background:#fff; border-bottom:1px solid #ECEEF2;}
  .b1cc i{font-style:normal; width:24px; height:24px; border-radius:7px; background:#D97757; color:#fff; font-size:13px; font-weight:800; display:inline-flex; align-items:center; justify-content:center; flex:none;}
  .b1cc .bar b{font-size:15px; color:#1F1F1F;}
  .b1cc .msgs{flex:1; padding:12px 14px; display:flex; flex-direction:column; gap:9px; overflow:hidden;}
  .b1cc .mu{align-self:flex-end; max-width:78%; background:#EFEDE8; color:#1F1F1F; font-size:14.5px; padding:9px 13px; border-radius:16px; opacity:0; animation:b1in .3s forwards;}
  .b1cc .mu .att{display:block; font-size:12px; color:#6B6B6B; background:#fff; border:1px solid #E2E0DA; border-radius:8px; padding:4px 8px; margin-bottom:6px;}
  .b1cc .ma{display:flex; gap:9px; align-items:flex-start; max-width:92%; opacity:0; animation:b1in .3s forwards;}
  .b1cc .ma p{margin:0; font-size:14.5px; line-height:1.5; color:#1F1F1F;}
  .b1cc .inp{margin:0 12px 12px; display:flex; align-items:center; justify-content:space-between; background:#fff; border:1px solid #E2E5EA; border-radius:14px; padding:9px 12px;}
  .b1cc .inp span{font-size:13.5px; color:#9A9A9A;} .b1cc .inp em{font-style:normal; width:26px; height:26px; border-radius:8px; background:#D97757; color:#fff; display:flex; align-items:center; justify-content:center; font-weight:800;}
  .b1cc .mid{display:flex; flex-direction:column; align-items:center; justify-content:center; gap:10px;}
  .b1cc .llm{position:relative; width:82px; height:82px; border-radius:50%; background:#16233A; color:#fff; font-weight:800; font-size:17px; display:flex; align-items:center; justify-content:center;}
  .b1cc .gl{position:absolute; inset:-7px; border-radius:50%; border:5px solid #F28C28; opacity:0; animation:b1gl .9s;}
  .b1cc .mid small{font-size:13px; font-weight:700; color:#E07A12; text-align:center; line-height:1.4;}
  .b1cc .cw{border:2px dashed #16233A; border-radius:14px; background:#FBFCFE; padding:10px 12px; display:flex; flex-direction:column; gap:5px; height:430px; overflow:hidden;}
  .b1cc .ch{font-size:13.5px; font-weight:800; color:#5A6B80; margin-bottom:2px;}
  .b1cc .ln{font-size:13.5px; line-height:1.45; color:#16233A; padding:5px 9px; border-radius:7px; opacity:0;}
  .b1cc .ln b{font-weight:800;} .b1cc .ln.s b{color:#5A6B80;} .b1cc .ln.u b{color:#2F5FB3;} .b1cc .ln.a b{color:#C0612B;}
  @keyframes b1fl{0%{background:transparent} 40%{background:#FFE3C4} 100%{background:transparent}}
  @keyframes b1gl{0%{opacity:0} 30%{opacity:1} 100%{opacity:0}}
  @media print{.b1cc .mu,.b1cc .ma,.b1cc .ln{opacity:1; animation:none}}
"""


def prompt_limit2():
    """프롬프트만의 한계 — 상자 셋(노션 회의록 · 채팅창 · 내 파일) 사이 사람 손 두 번이 회의마다 깜빡 · 위 숫자 1 → 2 → 3.
    상자는 제자리 · 손 칩만 켜졌다 꺼짐. 6초 × SPEED · 한 번."""
    from anim import K, N, O, R, W, _D, _t
    D = 6.4
    d = _D("b1p2", D)
    pc = lambda t: t / D * 100  # noqa: E731
    boxes = [(20, "노션 회의록"), (440, "채팅창"), (860, "내 파일")]
    s = ""
    for x, name in boxes:
        s += (f'<rect x="{x}" y="120" width="280" height="140" rx="18" fill="{W}" stroke="{N}" stroke-width="3"/>'
              + _t(x + 140, 190, name, "tt", extra='style="font-size:26px"'))
    for x in (310, 730):
        s += f'<path d="M{x} 190 H{x + 120}" stroke="#C9CFD8" stroke-width="4" marker-end="url(#{d.id("k")})"/>'
    hands = [(310, "복사 · 붙여 넣기"), (730, "표 옮겨 저장")]
    for r, day in enumerate(("11/3 회의", "11/5 회의", "11/10 회의")):
        t0 = .3 + 2 * r
        end = t0 + 2 if r < 2 else None
        s += f'<g {d.show(pc(t0), pc(end) - 2 if end else None)}>' + _t(580, 50, day, "tt", extra='style="font-size:30px"') + "</g>"
        for j, (x, lab) in enumerate(hands):
            ta, tb = t0 + .3 + .7 * j, t0 + 1.0 + .7 * j
            s += (f'<g {d.show(pc(ta), pc(tb))}><rect x="{x + 6}" y="276" width="108" height="44" rx="12" fill="{R}"/>'
                  + _t(x + 60, 298, "사람 손", "tw", extra='style="font-size:16px"')
                  + f'<path d="M{x} 190 H{x + 120}" stroke="{R}" stroke-width="5" marker-end="url(#{d.id("r")})"/>'
                  + _t(x + 60, 344, lab, "tn", extra=f'style="font-size:15px;fill:{R}"') + "</g>")
    s += (f'<g {d.show(pc(6.0))}><rect x="230" y="370" width="700" height="52" rx="26" fill="#FDECEA" stroke="{R}" stroke-width="2.5"/>'
          + _t(580, 396, "회의마다 사람이 옮기고 · 형식도 다시 설명", "tn", extra=f'style="fill:{R};font-size:19px"') + "</g>")
    return d.svg(1160, 430, s)


def context_size():
    """컨텍스트 — 왼쪽 「모델의 기억」(안 = 지금 읽는 글 · 밖 = 모름) · 오른쪽 100만 토큰의 분량.
    A4 칸 720개가 열 단위로 차오르고 → 책 세 권 → 회의록 환산. 숫자: posco-dx 1M 토큰의 분량
    (한국어 129만 자 · 실측 0.77토큰/자 · A4 1,800자 → 약 720쪽 · 책 2~3권) · 회의록 하나 약 300자(labs 원본 3개 평균)."""
    from anim import K, N, O, OK, S, W, _D, _t
    D = 7
    d = _D("b1cs", D)
    pc = lambda t: t / D * 100  # noqa: E731
    # 왼쪽 · 모델의 기억
    s = (_t(0, 18, "컨텍스트 = 모델의 기억", "tt", "start", 'style="font-size:20px"')
         + f'<rect x="0" y="40" width="380" height="250" rx="20" fill="#FFF3E6" stroke="{O}" stroke-width="3"/>'
         + _t(20, 66, "지금 기억하고 있는 글", "to", "start", 'style="font-size:15px"'))
    for i, (txt, t) in enumerate([("지시 · 역할", .2), ("지금까지의 대화", .45), ("붙여 넣은 회의록", .7), ("도구 결과", .95)]):
        y = 86 + i * 48
        s += f'<g {d.show(pc(t))}><rect x="24" y="{y}" width="332" height="38" rx="10" fill="{W}" stroke="#E6B98C" stroke-width="2"/>' + _t(40, y + 19, txt, "tn", "start", 'style="font-size:16px"') + "</g>"
    s += (f'<g {d.show(pc(1.3))}><rect x="0" y="306" width="380" height="54" rx="14" fill="#F4F6F9" stroke="#C9CFD8" stroke-width="2" stroke-dasharray="6 5"/>'
          + _t(20, 333, "기억 밖 · 어제 대화 · 안 보여 준 파일 = 모름", "ts", "start", 'style="font-size:14.5px"') + "</g>")
    # 오른쪽 · 100만 토큰
    X = 430
    s += _t(X, 18, "2026 주요 모델 · 100만 토큰을 한 번에 기억", "tt", "start", 'style="font-size:20px"')
    cols, rows, cw = 72, 10, 9
    for c in range(cols):
        t = 1.5 + c * .03
        s += f'<g {d.show(pc(t))}>' + "".join(f'<rect x="{X + c * cw}" y="{48 + r * 12}" width="7" height="10" rx="1.5" fill="{K}"/>' for r in range(rows)) + "</g>"
    s += f'<g {d.show(pc(3.7))}>' + _t(X, 186, "A4 약 720쪽 · 한국어 약 129만 자", "tn", "start", 'style="font-size:17px"') + "</g>"
    # 책 세 권 (셋째는 반쯤)
    for i in range(3):
        bx = X + i * 74
        h = 120 if i < 2 else 70
        s += (f'<g {d.show(pc(4.1 + i * .3))}><rect x="{bx}" y="{330 - h}" width="60" height="{h}" rx="6" fill="{O if i < 2 else "#F6C99A"}"/>'
              f'<rect x="{bx + 8}" y="{330 - h + 14}" width="44" height="6" rx="3" fill="{W}" fill-opacity=".7"/></g>')
    s += f'<g {d.show(pc(5.0))}>' + _t(X + 230, 280, "책 2~3권", "tt", "start", f'style="font-size:24px;fill:{O}"') + "</g>"
    s += (f'<g {d.show(pc(5.6))}><rect x="{X + 380}" y="214" width="350" height="116" rx="16" fill="#EAF5EB" stroke="{OK}" stroke-width="2.5"/>'
          + _t(X + 400, 244, "실습 회의록으로 치면", "ts", "start", 'style="font-size:14.5px"')
          + _t(X + 400, 280, "약 4,300개", "tt", "start", f'style="font-size:28px;fill:{OK}"')
          + _t(X + 400, 312, "매주 하나씩 약 80년치", "tn", "start", 'style="font-size:16px"') + "</g>")
    return d.svg(1160, 364, s)


def lost_middle():
    """가운데를 놓침 — 정답 문장 위치(앞 · 가운데 · 끝)별 정확도 U자 곡선. 모양만 · 숫자 없음.
    위 띠 = 긴 컨텍스트(회의록 20개)에서 정답 칸이 앞 → 가운데 → 끝으로 자리만 바뀌며 켜지고, 곡선 위 점이 같은 때 켜짐.
    출처: Liu et al. 「Lost in the Middle」 (TACL · arXiv 2307.03172) — 정답이 앞 · 끝에 있을 때 성능이 가장 높음."""
    from anim import K, N, O, OK, R, S, W, _D, _t
    D = 6
    d = _D("b1lm", D)
    pc = lambda t: t / D * 100  # noqa: E731
    X0, W0 = 120, 900
    s = _t(X0, 18, "컨텍스트 · 회의록 20개를 한 번에", "tn", "start", 'style="font-size:15px"')
    for i in range(20):
        s += f'<rect x="{X0 + i * 45}" y="34" width="40" height="34" rx="6" fill="#E3E7EC"/>'
    pos = [(0, "앞", .5, OK), (10, "가운데", 2.0, R), (19, "끝", 3.5, OK)]
    # 곡선 (U자 · 모양만)
    gx = lambda f: X0 + 20 + f * (W0 - 40)  # noqa: E731
    pts = [(0, 130), (.15, 190), (.35, 250), (.5, 268), (.65, 250), (.85, 190), (1, 140)]
    path = "M" + " L".join(f"{gx(f):.0f} {y}" for f, y in pts)
    s += (f'<line x1="{X0}" y1="300" x2="{X0 + W0}" y2="300" stroke="#C9CFD8" stroke-width="2"/>'
          f'<line x1="{X0}" y1="100" x2="{X0}" y2="300" stroke="#C9CFD8" stroke-width="2"/>'
          + _t(X0 - 12, 112, "정확도", "ts", "end", 'style="font-size:14px"') + _t(X0 - 12, 128, "높음", "ts", "end", 'style="font-size:12px"')
          + _t(X0 - 12, 290, "낮음", "ts", "end", 'style="font-size:12px"')
          + _t(X0 + W0 / 2, 322, "정답 문장이 있는 위치", "ts", extra='style="font-size:14px"'))
    s += f'<path d="{path}" fill="none" stroke="{N}" stroke-width="4" stroke-linejoin="round" {d.show(pc(.2))}/>'
    for k, (i, lab, t, col) in enumerate(pos):
        end = pos[k + 1][2] if k < 2 else None
        x = X0 + i * 45
        s += f'<g {d.show(pc(t), pc(end) - 2 if end else None)}><rect x="{x}" y="34" width="40" height="34" rx="6" fill="{col}"/>' + _t(x + 20, 51, "정답", "tw", extra='style="font-size:12px"') + "</g>"
        f = i / 19
        y = 130 if i == 0 else (268 if i == 10 else 140)
        lx = gx(f) + (70 if i == 0 else (-60 if i == 19 else 0))
        s += (f'<g {d.show(pc(t))}><circle cx="{gx(f):.0f}" cy="{y}" r="11" fill="{col}"/>'
              + _t(lx, y + (-24 if i != 10 else 30), lab + (" · 잘 찾음" if col == OK else " · 놓침"), "tn", extra=f'style="font-size:15px;fill:{col}"') + "</g>")
    s += (f'<g {d.show(pc(4.6))}><rect x="{X0}" y="344" width="{W0}" height="44" rx="22" fill="#FDECEA" stroke="{R}" stroke-width="2"/>'
          + _t(X0 + W0 / 2, 366, "많이 넣을수록 중간 자료는 흐려짐 · 중요한 것은 앞이나 끝에", "tn", extra=f'style="fill:{R};font-size:16px"') + "</g>")
    return d.svg(1160, 396, s)


def token_grow():
    """토큰 사용량 — 턴마다 처음부터 다시 읽음 → 한 턴에 읽는 양(막대)이 늘고, 오른쪽 누적 숫자가 커짐. 계산 예:
    시작 3만 토큰(지시 · 도구 목록 · CLAUDE.md · posco-dx 실측 「말 한마디 전 3만+」) · 턴마다 5천 토큰 추가 · 10턴."""
    from anim import K, N, O, R, S, W, _D, _t
    D = 6
    d = _D("b1tg", D)
    pc = lambda t: t / D * 100  # noqa: E731
    base, add, n = 30, 5, 10                     # 천 토큰
    per = [base + add * i for i in range(n)]
    cum = [sum(per[:i + 1]) for i in range(n)]
    X0, Y0, H = 60, 320, 250
    sc = H / per[-1]
    s = (f'<line x1="{X0}" y1="{Y0}" x2="{X0 + n * 78}" y2="{Y0}" stroke="#C9CFD8" stroke-width="2"/>'
         + _t(X0, 26, "한 턴에 읽는 토큰 · 계산 예 (시작 3만 · 턴마다 5천 추가)", "tn", "start", 'style="font-size:15px"'))
    for i in range(n):
        x = X0 + 12 + i * 78
        t = .3 + i * .35
        hp = per[i] * sc
        s += (f'<g {d.show(pc(t))}><rect x="{x}" y="{Y0 - hp:.0f}" width="52" height="{hp:.0f}" rx="6" fill="{O if i == n - 1 else N}"/>'
              + _t(x + 26, Y0 - hp - 12, f"{per[i] / 10:g}만", "tn", extra='style="font-size:13px"') + "</g>"
              + _t(x + 26, Y0 + 18, f"{i + 1}턴", "ts", extra='style="font-size:13px"'))
    for i in range(n):
        t = .3 + i * .35
        end = .3 + (i + 1) * .35 if i < n - 1 else None
        s += f'<g {d.show(pc(t), pc(end) - 1 if end else None)}>' + _t(1000, 170, f"{cum[i] / 10:g}만", "tt", extra=f'style="font-size:46px;fill:{O}"') + "</g>"
    s += _t(1000, 110, "지금까지 쓴 토큰", "tn", extra='style="font-size:16px"')
    s += (f'<g {d.show(pc(4.2))}><rect x="{X0}" y="352" width="1080" height="40" rx="20" fill="{N}"/>'
          + _t(X0 + 540, 372, "대화가 길수록 한 턴이 비싸짐 · 10턴째는 1턴보다 2.5배 · 10턴 누적 52.5만", "tw", extra='style="font-size:15px"') + "</g>")
    return d.svg(1160, 398, s)



def prompt_repeat():
    """프롬프트의 한계 — 채팅 앱 화면. 왼쪽 채팅 목록(11/3 · 11/5 · 11/10)이 차례로 선택되고, 오른쪽 화면에는 매번 같은 긴 프롬프트를
    다시 붙여 넣은 말풍선. 위 숫자 「같은 프롬프트 붙여 넣기 N번」. 화면 칸은 제자리 · 내용만 바뀜."""
    from anim import SPEED
    sp = lambda x: f"{x * SPEED:.2f}s"  # noqa: E731
    days = ["11/3 주간회의 정리", "11/5 프로모션회의 정리", "11/10 주간회의 정리"]
    prompt = ("너는 회의록 정리 담당이야. 아래 회의록에서 할 일만 뽑아서 담당 · 기한 표로 정리해 줘. "
              "기한이 없으면 기한 미정이라고 쓰고, 원문 한 줄을 근거로 붙여 줘. 고객 명단 같은 개인정보는 빼 줘.")
    T = [.3, 1.9, 3.5]
    side, panes, cnt = "", "", ""
    for k, day in enumerate(days):
        out = f", b1out .2s {sp(T[k + 1])} forwards" if k < 2 else ""
        side += f'<div class="it" style="animation:b1sel .25s {sp(T[k])} forwards{", b1uns .2s " + sp(T[k + 1]) + " forwards" if k < 2 else ""}">{day}</div>'
        panes += (f'<div class="pn" style="animation:b1in .25s {sp(T[k])} forwards{out}">'
                  f'<div class="mu"><span class="att">회의록 본문 붙여 넣음 · {day.split()[0]}</span>{prompt}</div>'
                  f'<div class="ma"><i>C</i><p>할 일 표를 만들었어. 담당 · 기한 · 근거 순서.</p></div></div>')
        cout = f", b1out .1s {sp(T[k + 1] + .5)} forwards" if k < 2 else ""
        cnt += f'<b style="animation:b1in .2s {sp(T[k] + .5)} forwards{cout}">{k + 1}번</b>'
    return (f'<div class="b1pr"><div class="app"><div class="sd"><div class="nw">+ 새 채팅</div>{side}</div>'
            f'<div class="mn"><div class="bar"><i>C</i><b>Claude</b></div><div class="stage">{panes}</div>'
            f'<div class="inp"><span>메시지 입력</span><em>↑</em></div></div></div>'
            f'<div class="cn"><small>같은 프롬프트<br/>붙여 넣기</small><div class="nums">{cnt}</div></div></div>')


CSS += """
  /* 1장 · 프롬프트의 한계 (b1pr) — 채팅 앱 화면 */
  .b1pr{display:grid; grid-template-columns:1fr 170px; gap:22px; align-items:center; margin-top:6px;}
  .b1pr .app{display:grid; grid-template-columns:230px 1fr; height:420px; border:1px solid #E2E5EA; border-radius:18px; overflow:hidden; box-shadow:0 6px 18px rgba(22,35,58,.08);}
  .b1pr .sd{background:#F3F2EE; padding:14px 10px; display:flex; flex-direction:column; gap:6px; border-right:1px solid #E6E4DF;}
  .b1pr .nw{font-size:14px; font-weight:700; color:#1F1F1F; padding:8px 10px; border-radius:10px; background:#fff; border:1px solid #E2E0DA; margin-bottom:8px;}
  .b1pr .it{font-size:14px; color:#4A4A4A; padding:9px 10px; border-radius:10px;}
  @keyframes b1sel{to{background:#E3E0D8; color:#1F1F1F; font-weight:700}} @keyframes b1uns{to{background:transparent; color:#4A4A4A; font-weight:400}}
  .b1pr .mn{background:#FAFAF8; display:flex; flex-direction:column;}
  .b1pr .bar{display:flex; align-items:center; gap:10px; padding:11px 16px; background:#fff; border-bottom:1px solid #ECEEF2;}
  .b1pr i{font-style:normal; width:24px; height:24px; border-radius:7px; background:#D97757; color:#fff; font-size:13px; font-weight:800; display:inline-flex; align-items:center; justify-content:center; flex:none;}
  .b1pr .bar b{font-size:15px;}
  .b1pr .stage{position:relative; flex:1;}
  .b1pr .pn{position:absolute; inset:0; padding:16px 18px; display:flex; flex-direction:column; gap:12px; opacity:0;}
  .b1pr .mu{align-self:flex-end; max-width:86%; background:#EFEDE8; font-size:15px; line-height:1.55; color:#1F1F1F; padding:11px 14px; border-radius:16px;}
  .b1pr .mu .att{display:block; font-size:12.5px; color:#6B6B6B; background:#fff; border:1px solid #E2E0DA; border-radius:8px; padding:4px 8px; margin-bottom:7px;}
  .b1pr .ma{display:flex; gap:9px;} .b1pr .ma p{margin:0; font-size:15px; color:#1F1F1F;}
  .b1pr .inp{margin:0 14px 14px; display:flex; justify-content:space-between; align-items:center; background:#fff; border:1px solid #E2E5EA; border-radius:14px; padding:9px 12px;}
  .b1pr .inp span{font-size:13.5px; color:#9A9A9A;} .b1pr .inp em{font-style:normal; width:26px; height:26px; border-radius:8px; background:#D97757; color:#fff; display:flex; align-items:center; justify-content:center; font-weight:800;}
  .b1pr .cn{text-align:center;} .b1pr .cn small{font-size:15px; font-weight:700; color:#5A6B80; line-height:1.4;}
  .b1pr .nums{position:relative; height:80px; margin-top:6px;}
  .b1pr .nums b{position:absolute; left:0; right:0; font-size:56px; color:#C0392B; opacity:0;}
  @keyframes b1out{to{opacity:0}}
  @media print{.b1pr .pn:last-child,.b1pr .nums b:last-child{opacity:1; animation:none}}
"""


def _term(lines, sp, head="Claude Code · meeting_agent", req="11/10 회의록 정리해서 out/ 에 저장해 줘"):
    """Claude Code 터미널 화면 — 요청 한 줄 뒤에 줄이 차례로 뜸. lines: (시각, 종류 dot|tool|done, 글, 꼬리표)."""
    body = f'<div class="rq">&gt; {req}</div>'
    for t, kind, txt, tag in lines:
        tg = f'<u>{tag}</u>' if tag else ""
        body += f'<div class="l {kind}" style="animation-delay:{sp(t)}">{txt}{tg}</div>'
    return f'<div class="b1tm"><div class="tb"><s></s><s></s><s></s><span>{head}</span></div><div class="tx">{body}</div></div>'


def _chatwin(msgs, sp, title="Claude", h=None):
    """채팅 앱 화면 — msgs: (시각, u|a, 글)."""
    body = ""
    for t, who, txt in msgs:
        if who == "u":
            body += f'<div class="mu" style="animation-delay:{sp(t)}">{txt}</div>'
        else:
            body += f'<div class="ma" style="animation-delay:{sp(t)}"><i>C</i><p>{txt}</p></div>'
    st = f' style="height:{h}px"' if h else ""
    return (f'<div class="b1ch"{st}><div class="bar"><i>C</i><b>{title}</b></div><div class="msgs">{body}</div>'
            '<div class="inp"><span>메시지 입력</span><em>↑</em></div></div>')


def _sp():
    from anim import SPEED
    return lambda x: f"{x * SPEED:.2f}s"


def chat_steps():
    """채팅의 한계 — 채팅 앱에 내가 다섯 번 시킴 · 오른쪽 숫자 「내가 보낸 메시지」. 화면 그대로 · 말풍선만 쌓임."""
    sp = _sp()
    pairs = [("회의록 읽어 줘", "읽었어. 다음은?"), ("할 일 뽑아 줘", "두 개 뽑았어."), ("표로 저장해 줘", "파일 저장은 못 해. 표는 여기 있어."),
             ("원본이랑 맞는지 보고 고쳐 줘", "회의록을 다시 붙여 주면 볼게.")]
    msgs, cnt = [], ""
    for k, (u, a) in enumerate(pairs):
        t = .2 + .7 * k
        msgs += [(t, "u", u), (t + .3, "a", a)]
        out = f", b1out .1s {sp(t + .7)} forwards" if k < 3 else ""
        cnt += f'<b style="animation:b1in .15s {sp(t)} forwards{out}">{k + 1}</b>'
    return (f'<div class="b1cs2">{_chatwin(msgs, sp, h=420)}<div class="cn"><small>내가 보낸 메시지</small>'
            f'<div class="nums">{cnt}</div><p>다음 단계 · 확인 · 저장은<br/>매번 내가 시킴</p></div></div>')


def agent_def():
    """에이전트 — 요청 한 줄 → 스스로 판단 · 도구 · 확인을 이어 가다 끝냄. 줄 옆 꼬리표(판단 · 도구 · 확인).
    오른쪽 정의 · Anthropic 「Building effective agents」(2024.12) 「LLM이 스스로 과정과 도구 사용을 정하는 시스템」."""
    sp = _sp()
    lines = [(.4, "dot", "● 원본 회의록부터 찾을게", "판단"), (.8, "tool", "  ⎿ Glob 원본/*.md → 3개", "도구"),
             (1.2, "tool", "  ⎿ Read 2026-11-10_주간회의.md", "도구"), (1.6, "dot", "● 할 일 두 개 · 기한 없는 것 하나", "판단"),
             (2.0, "tool", "  ⎿ Write out/11-10_정리.md", "도구"), (2.4, "dot", "● 원본과 다시 대조 · 빠진 것 없음", "확인"),
             (2.8, "done", "✓ 저장했어. 할 일 2 · 기한 미정 1", "")]
    return (f'<div class="b1ad">{_term(lines, sp)}<div class="df" style="animation-delay:{sp(3.2)}">'
            '<b>에이전트</b><p>목표 하나를 받아<br/>스스로 판단하고 · 도구를 쓰고 · 확인하며<br/>끝날 때까지 이어 가는 LLM</p>'
            '<small>Anthropic · LLM이 스스로 과정과 도구 사용을 정하는 시스템</small></div></div>')


def llm_vs_agent():
    """LLM과 에이전트 — 같은 요청을 채팅(LLM)과 Claude Code(에이전트)에 동시에. 아래 한 줄씩 차이."""
    sp = _sp()
    left = _chatwin([(.2, "u", "11/10 회의록 정리해서 파일로 저장해 줘"),
                     (.8, "a", "파일을 열거나 저장할 수는 없어. 회의록을 붙여 주면 표로 정리해 줄게.")], sp, h=300)
    right = _term([(.6, "tool", "  ⎿ Glob 원본/*.md", ""), (1.0, "tool", "  ⎿ Read 2026-11-10_주간회의.md", ""),
                   (1.4, "tool", "  ⎿ Write out/11-10_정리.md", ""), (1.8, "done", "✓ 저장했어. 할 일 2 · 기한 미정 1", "")], sp,
                  req="11/10 회의록 정리해서 파일로 저장해 줘")
    return (f'<div class="b1lv"><div><h4>LLM · 채팅</h4>{left}<p class="ng" style="animation-delay:{sp(2.2)}">글로 답하고 끝 · 일은 사람이</p></div>'
            f'<div><h4>에이전트 · Claude Code</h4>{right}<p class="ok" style="animation-delay:{sp(2.2)}">도구로 직접 · 끝날 때까지 이어 감</p></div></div>')


CSS += """
  /* 1장 · 공용 채팅 창 (b1ch) · 터미널 (b1tm) */
  .b1ch{border:1px solid #E2E5EA; border-radius:18px; background:#FAFAF8; display:flex; flex-direction:column; overflow:hidden; box-shadow:0 6px 18px rgba(22,35,58,.08);}
  .b1ch .bar,.b1tm .tb{display:flex; align-items:center; gap:10px; padding:10px 16px; background:#fff; border-bottom:1px solid #ECEEF2;}
  .b1ch i,.b1ad i{font-style:normal; width:24px; height:24px; border-radius:7px; background:#D97757; color:#fff; font-size:13px; font-weight:800; display:inline-flex; align-items:center; justify-content:center; flex:none;}
  .b1ch .bar b{font-size:15px;}
  .b1ch .msgs{flex:1; padding:12px 14px; display:flex; flex-direction:column; gap:7px; overflow:hidden;}
  .b1ch .mu{align-self:flex-end; max-width:80%; background:#EFEDE8; font-size:14.5px; color:#1F1F1F; padding:8px 13px; border-radius:16px; opacity:0; animation:b1in .25s forwards;}
  .b1ch .ma{display:flex; gap:9px; max-width:92%; opacity:0; animation:b1in .25s forwards;} .b1ch .ma p{margin:0; font-size:14.5px; line-height:1.5; color:#1F1F1F;}
  .b1ch .inp{margin:0 12px 12px; display:flex; justify-content:space-between; align-items:center; background:#fff; border:1px solid #E2E5EA; border-radius:14px; padding:8px 12px;}
  .b1ch .inp span{font-size:13.5px; color:#9A9A9A;} .b1ch .inp em{font-style:normal; width:26px; height:26px; border-radius:8px; background:#D97757; color:#fff; display:flex; align-items:center; justify-content:center; font-weight:800;}
  .b1tm{border-radius:14px; overflow:hidden; background:#1C1B19; box-shadow:0 6px 18px rgba(22,35,58,.15);}
  .b1tm .tb{background:#2A2926; border-bottom:none;} .b1tm .tb s{width:11px; height:11px; border-radius:50%; background:#5A5853;} .b1tm .tb span{font-size:13px; color:#B9B5AC; margin-left:6px;}
  .b1tm .tx{padding:16px 18px; font-family:var(--mono,monospace); font-size:15px; line-height:1.9; color:#E8E4DA; min-height:260px;}
  .b1tm .rq{color:#fff; font-weight:700; margin-bottom:6px;}
  .b1tm .l{opacity:0; animation:b1in .25s forwards; display:flex; justify-content:space-between; gap:12px;}
  .b1tm .l.dot{color:#F2A97E;} .b1tm .l.tool{color:#A9A49A;} .b1tm .l.done{color:#8FD19E; font-weight:700;}
  .b1tm .l u{text-decoration:none; font-family:var(--sans,sans-serif); font-size:12.5px; font-weight:800; color:#1C1B19; background:#F28C28; border-radius:6px; padding:0 8px; height:22px; line-height:22px; align-self:center;}
  /* 채팅의 한계 (b1cs2) */
  .b1cs2{display:grid; grid-template-columns:1fr 220px; gap:24px; align-items:center;}
  .b1cs2 .cn{text-align:center;} .b1cs2 .cn small{font-size:16px; font-weight:700; color:#5A6B80;}
  .b1cs2 .nums{position:relative; height:96px;} .b1cs2 .nums b{position:absolute; left:0; right:0; font-size:80px; color:#C0392B; opacity:0;}
  .b1cs2 .cn p{font-size:16px; font-weight:700; color:#16233A; line-height:1.5;}
  /* 에이전트 정의 (b1ad) */
  .b1ad{display:grid; grid-template-columns:1fr 340px; gap:26px; align-items:center; margin-top:6px;}
  .b1ad .df{border:3px solid #F28C28; background:#FFF3E6; border-radius:18px; padding:24px; opacity:0; animation:b1in .35s forwards;}
  .b1ad .df b{font-size:30px; color:#E07A12;} .b1ad .df p{font-size:20px; font-weight:700; line-height:1.55; color:#16233A; margin:12px 0;}
  .b1ad .df small{font-size:13.5px; color:#5A6B80;}
  /* LLM과 에이전트 (b1lv) */
  .b1lv{display:grid; grid-template-columns:1fr 1fr; gap:26px; margin-top:4px;}
  .b1lv h4{margin:0 0 8px; font-size:19px; color:#16233A;} .b1lv .b1tm .tx{min-height:252px;}
  .b1lv > div > p{margin:12px 0 0; font-size:17px; font-weight:800; padding:9px 14px; border-radius:10px; border-left:5px solid; opacity:0; animation:b1in .3s forwards;}
  .b1lv > div > p.ng{background:#FDECEA; color:#C0392B; border-color:#C0392B;} .b1lv > div > p.ok{background:#E6F4EC; color:#1E7B45; border-color:#2E8B57;}
  @media print{.b1ch .mu,.b1ch .ma,.b1tm .l,.b1ad .df,.b1lv p{opacity:1; animation:none}}
"""


def single_agent():
    """단일 Agent의 한계 — 에이전트 하나가 회의록 3개 읽기 → 정리 → 검토를 한 컨텍스트에 차례로 쌓음.
    막대가 한도선을 넘으면 앞 칸이 흐려지고(가운데를 놓침), 검토 칸은 같은 컨텍스트 = 자기 답 채점. 아래 시간 눈금 = 하나씩 차례로."""
    from anim import K, N, O, OK, R, S, W, _D, _t
    D = 6
    d = _D("b1sa", D)
    pc = lambda t: t / D * 100  # noqa: E731
    X0, Y, H, LIM = 230, 110, 70, 860
    segs = [("11/3 회의록 읽기", 210, "#4A86E8"), ("11/5 회의록 읽기", 210, "#4A86E8"), ("11/10 회의록 읽기", 210, "#4A86E8"),
            ("할 일 정리", 150, N), ("자기 검토", 130, O)]
    s = (f'<rect x="0" y="{Y - 10}" width="200" height="{H + 20}" rx="16" fill="{N}"/>'
         + _t(100, Y + 24, "에이전트 1개", "tw", extra='style="font-size:19px"') + _t(100, Y + 50, "혼자 다 함", "tw", extra='style="font-size:13px;fill:#C9D3E0"')
         + _t(X0, Y - 26, "이 에이전트의 컨텍스트", "tn", "start", 'style="font-size:15px"')
         + f'<rect x="{X0}" y="{Y}" width="{LIM}" height="{H}" rx="10" fill="#F4F6F9" stroke="#C9CFD8" stroke-width="2"/>'
         + f'<line x1="{X0 + LIM}" y1="{Y - 14}" x2="{X0 + LIM}" y2="{Y + H + 14}" stroke="{R}" stroke-width="3" stroke-dasharray="6 4"/>'
         + _t(X0 + LIM, Y - 22, "한도", "tn", extra=f'style="font-size:14px;fill:{R}"'))
    x = X0
    for i, (lab, w, col) in enumerate(segs):
        t = .3 + i * .55
        s += (f'<g {d.show(pc(t))}><rect x="{x}" y="{Y}" width="{w - 4}" height="{H}" rx="8" fill="{col}"/>'
              + _t(x + (w - 4) / 2, Y + H / 2, lab, "tw", extra='style="font-size:14px"') + "</g>")
        # 시간 눈금
        s += (f'<g {d.show(pc(t))}><rect x="{X0 + i * 130}" y="{Y + 150}" width="122" height="34" rx="8" fill="{col}" fill-opacity=".18" stroke="{col}" stroke-width="2"/>'
              + _t(X0 + i * 130 + 61, Y + 167, f"{i + 1}번째", "tn", extra='style="font-size:14px"') + "</g>")
        x += w
    s += _t(X0, Y + 132, "일하는 순서 · 하나 끝나야 다음", "tn", "start", 'style="font-size:15px"')
    # 한도 넘침 → 앞 칸 흐려짐
    s += (f'<g {d.show(pc(3.2))}><rect x="{X0}" y="{Y}" width="206" height="{H}" rx="8" fill="{W}" fill-opacity=".7"/>'
          + _t(X0 + 103, Y + H + 20, "앞 내용 흐려짐", "tn", extra=f'style="font-size:13.5px;fill:{R}"') + "</g>")
    # 문제 셋
    probs = [("① 한 컨텍스트에 다 쌓임", "한도를 넘고 앞 내용을 놓침", 3.4), ("② 하나씩 차례로", "회의록 3개도 줄 서서 기다림", 3.8),
             ("③ 자기 답을 자기가 검토", "같은 머리라 같은 실수를 못 봄", 4.2)]
    for i, (h, sub, t) in enumerate(probs):
        bx = i * 390
        s += (f'<g {d.show(pc(t))}><rect x="{bx}" y="{Y + 214}" width="370" height="72" rx="14" fill="#FDECEA" stroke="{R}" stroke-width="2"/>'
              + _t(bx + 18, Y + 240, h, "tn", "start", f'style="fill:{R};font-size:17px"') + _t(bx + 18, Y + 266, sub, "ts", "start", 'style="font-size:14px"') + "</g>")
    return d.svg(1160, 400, s)


def multi_agent():
    """멀티에이전트 오케스트레이션 — 같은 일을 오케스트레이터가 나눠 맡김. 조사 Agent 셋이 각자 컨텍스트(회의록 하나)를 동시에 채우고,
    검토 Agent는 원본 + 결과만 따로 읽음. 오케스트레이터 컨텍스트에는 짧은 요약만. 단일 Agent 장과 같은 막대 모양 · 같은 회의록."""
    from anim import K, N, O, OK, R, S, W, _D, _t
    D = 6
    d = _D("b1ma", D)
    pc = lambda t: t / D * 100  # noqa: E731
    X0, LIM = 230, 860
    lanes = [("오케스트레이터", "나누고 · 합침", [("요약 3줄", 150, K, 2.2)], N),
             ("조사 Agent 1", "자기 컨텍스트", [("11/3 회의록 읽기", 210, "#4A86E8", .4)], "#2F5FB3"),
             ("조사 Agent 2", "자기 컨텍스트", [("11/5 회의록 읽기", 210, "#4A86E8", .4)], "#2F5FB3"),
             ("조사 Agent 3", "자기 컨텍스트", [("11/10 회의록 읽기", 210, "#4A86E8", .4)], "#2F5FB3"),
             ("검토 Agent", "다른 컨텍스트", [("원본 + 결과만", 210, O, 2.8)], "#C0612B")]
    s = _t(X0, 14, "에이전트마다 따로 가진 컨텍스트", "tn", "start", 'style="font-size:15px"')
    for i, (name, sub, segs, col) in enumerate(lanes):
        y = 32 + i * 62
        s += (f'<rect x="0" y="{y}" width="200" height="50" rx="12" fill="{col}"/>' + _t(100, y + 18, name, "tw", extra='style="font-size:15px"')
              + _t(100, y + 37, sub, "tw", extra='style="font-size:12px;fill:#E3E7EC"')
              + f'<rect x="{X0}" y="{y}" width="{LIM}" height="50" rx="10" fill="#F4F6F9" stroke="#E3E7EC" stroke-width="1.5"/>')
        x = X0
        for lab, w, c, t in segs:
            s += (f'<g {d.show(pc(t))}><rect x="{x}" y="{y}" width="{w - 4}" height="50" rx="8" fill="{c}"/>'
                  + _t(x + (w - 4) / 2, y + 25, lab, "tw", extra='style="font-size:14px"') + "</g>")
            x += w
        if 1 <= i <= 3:
            s += f'<g {d.show(pc(1.4))}>' + _t(X0 + 230, y + 25, "→ 요약 한 줄만 오케스트레이터에게", "ts", "start", 'style="font-size:14px"') + "</g>"
    s += (f'<line x1="{X0 + LIM}" y1="26" x2="{X0 + LIM}" y2="{32 + 5 * 62 - 6}" stroke="{R}" stroke-width="2.5" stroke-dasharray="6 4"/>'
          + _t(X0 + LIM - 6, 14, "한도", "tn", "end", f'style="font-size:13px;fill:{R}"'))
    gains = [("① 각자 컨텍스트", "모두 한도 한참 아래", 3.4), ("② 동시에", "조사 셋이 한 번에", 3.8), ("③ 따로 검토", "다른 머리가 원본과 대조", 4.2)]
    for i, (h, sub, t) in enumerate(gains):
        bx = i * 390
        s += (f'<g {d.show(pc(t))}><rect x="{bx}" y="348" width="370" height="64" rx="14" fill="#E6F4EC" stroke="{OK}" stroke-width="2"/>'
              + _t(bx + 18, 372, h, "tn", "start", f'style="fill:#1E7B45;font-size:17px"') + _t(bx + 18, 396, sub, "ts", "start", 'style="font-size:14px"') + "</g>")
    return d.svg(1160, 418, s)


def harness_ba():
    """회의록 정리 하네스 전후 — 같은 모델 · 같은 요청의 결과 파일 두 개(에디터 화면). 하네스 없이 = 틀린 칸 빨강 + 이유 꼬리표,
    하네스 붙인 뒤 = 같은 칸 초록. 결과 내용은 labs/meeting_agent 11/10 원본 · solution 결과에서."""
    sp = _sp()
    def doc(title, chips, rows, d0):
        ch = "".join(f"<em>{c}</em>" for c in chips)
        tr = ""
        for k, cells in enumerate(rows):
            td = ""
            for v, mark in cells:
                cls = f' class="{mark[0]}" style="animation-delay:{sp(d0 + .3 * k)}"' if mark else ""
                tag = f'<u style="animation-delay:{sp(d0 + .3 * k + .2)}">{mark[1]}</u>' if mark else ""
                td += f"<td{cls}>{v}{tag}</td>"
            tr += f"<tr>{td}</tr>"
        return (f'<div class="dc"><div class="tb"><span>out/11-10_정리.md</span>{ch}</div><table><tr><th>할 일</th><th>담당</th><th>기한</th><th>근거</th></tr>{tr}</table></div>')
    before = doc("하네스 없이", ["하네스 없음"], [
        [("보안팀 미팅", None), ("준호", None), ("11/14", ("ng", "지어낸 기한")), ("", ("ng", "근거 없음"))],
        [("메일 서버 수정", None), ("", ("ng", "담당 빠짐")), ("11/12", None), ("", ("ng", "근거 없음"))]], .4)
    after = doc("하네스 붙인 뒤", ["CLAUDE.md", "Skill", "Hook", "검토 Agent"], [
        [("보안팀 미팅 잡기", None), ("준호", None), ("기한 미정", ("ok", "원본에 없음")), ("「언제까지인지 정하지 않음」", ("ok", "원문 인용"))],
        [("메일 서버 수정 배포", None), ("정우", ("ok", "")), ("11/12", None), ("「11/12 수정 배포 예정」", ("ok", "원문 인용"))]], 1.4)
    return ('<div class="b1hb"><div class="rq">같은 모델 · 같은 요청 「11/10 회의록 정리해 줘」</div>'
            f'<div class="two"><div><h4 class="n">하네스 없이</h4>{before}</div><div><h4 class="o">하네스 붙인 뒤</h4>{after}</div></div></div>')


CSS += """
  /* 1장 · 회의록 정리 하네스 전후 (b1hb) — 결과 파일 두 개 */
  .b1hb .rq{width:max-content; margin:0 auto 14px; font-size:17px; font-weight:800; color:#16233A; background:#F4F6F9; border-radius:22px; padding:8px 20px;}
  .b1hb .two{display:grid; grid-template-columns:1fr 1fr; gap:24px;}
  .b1hb h4{margin:0 0 8px; font-size:20px;} .b1hb h4.n{color:#C0392B;} .b1hb h4.o{color:#1E7B45;}
  .b1hb .dc{border:1px solid #E2E5EA; border-radius:14px; overflow:hidden; background:#fff; box-shadow:0 6px 18px rgba(22,35,58,.08);}
  .b1hb .tb{display:flex; align-items:center; gap:6px; flex-wrap:wrap; padding:9px 14px; background:#F4F6F9; border-bottom:1px solid #E2E5EA;}
  .b1hb .tb span{font-family:var(--mono,monospace); font-size:13.5px; color:#16233A; margin-right:auto;}
  .b1hb .tb em{font-style:normal; font-size:12px; font-weight:800; color:#fff; background:#1F3A5F; border-radius:6px; padding:2px 7px;}
  .b1hb table{width:100%; border-collapse:collapse;}
  .b1hb th{font-size:13.5px; color:#5A6B80; text-align:left; padding:10px 12px; border-bottom:1px solid #E2E5EA;}
  .b1hb td{position:relative; font-size:16px; font-weight:700; color:#16233A; padding:22px 12px 26px; border-bottom:1px solid #EEF0F3; vertical-align:top;}
  .b1hb td.ng{animation:b1ng .3s forwards;} .b1hb td.ok{animation:b1ok .3s forwards;}
  @keyframes b1ng{to{background:#FDECEA; box-shadow:inset 0 0 0 2px #C0392B;}} @keyframes b1ok{to{background:#E6F4EC; box-shadow:inset 0 0 0 2px #2E8B57;}}
  .b1hb td u{position:absolute; left:10px; bottom:5px; text-decoration:none; font-size:12px; font-weight:800; opacity:0; animation:b1in .25s forwards;}
  .b1hb td.ng u{color:#C0392B;} .b1hb td.ok u{color:#1E7B45;}
  @media print{.b1hb td u{opacity:1; animation:none}}
"""


def lost_middle_fig():
    """Lost in the Middle — 논문 Figure 1(CC BY 4.0) + 오른쪽 읽는 법 세 줄. 숫자: 그림에서 읽은 값(약) · 56.1% 는 본문 수치."""
    rows = [("맨 앞에 정답", "약 76%", "ok"), ("가운데(10번째)에 정답", "약 54%", "ng"), ("맨 끝에 정답", "약 63%", "ok"),
            ("자료 없이 답할 때 (빨간 점선)", "56.1%", "mu")]
    r = "".join(f'<div class="r {c}" style="--d:{.4 + .35 * i:.2f}s"><span>{a}</span><b>{b}</b></div>' for i, (a, b, c) in enumerate(rows))
    return ('<div class="b1lf"><figure><img src="img/lost_in_middle_fig1.webp" alt="Lost in the Middle Figure 1 · 정답 문서 위치별 정확도"/>'
            '<figcaption>문서 20개(약 4천 토큰) 중 정답 문서의 위치 → 정확도 · GPT-3.5-Turbo</figcaption></figure>'
            f'<div class="rt"><h4>정답 문서 위치별 정확도</h4>{r}'
            '<p style="--d:2.0s">가운데에 두면 자료를 안 준 것보다 못함 · 중요한 것은 앞이나 끝에</p></div></div>')


def agent_limit2():
    """에이전트만의 한계 — Claude Code 터미널이 긴 작업을 이어 가는 동안 오른쪽 컨텍스트 사용량이 차오르고(제자리 단계),
    한도 근처 자동 요약에서 「원본은 고치지 마」가 빠짐 → 원본 수정 · 지어낸 기한 · 대조 없는 완료. 사람이 본 줄은 첫 줄 · 마지막 줄뿐.
    사고 예는 labs/meeting_agent 원본의 실제 함정(휴대촌 오타 · 보안팀 미팅 기한 없음)."""
    sp = _sp()
    lines = [(.3, "tool", "● Read 2026-11-03_주간회의.md", ""), (.55, "tool", "● Read 2026-11-05_프로모션회의.md", ""),
             (.8, "tool", "● Read 2026-11-10_주간회의.md", ""), (1.05, "dot", "● 세 회의록 할 일 표 작성", ""),
             (1.3, "sys", "  컨텍스트 거의 참 · 앞 대화를 자동 요약", "과부하"),
             (1.6, "tool", "● Grep 휴대촌 → 오타 발견", ""), (1.85, "bad", "● Edit 원본/2026-11-03_주간회의.md", "원본을 고침"),
             (2.1, "bad", "● 보안팀 미팅 기한 11/17 로 적음", "지어낸 기한"), (2.35, "tool", "● Write out/정리.md", ""),
             (2.6, "seen", "✓ 다 했어. 할 일 5개 정리 완료", "대조 없이 완료")]
    body = '<div class="rq seen">&gt; 11/3 · 11/5 · 11/10 회의록 다 정리해 줘</div>'
    for t, kind, txt, tag in lines:
        tg = f'<u>{tag}</u>' if tag else ""
        body += f'<div class="l {kind}" style="animation-delay:{sp(t)}">{txt}{tg}</div>'
    term = f'<div class="b1tm b1al2"><div class="tb"><s></s><s></s><s></s><span>Claude Code · meeting_agent</span></div><div class="tx">{body}</div></div>'
    lv = "".join(f'<i style="height:{h}%; animation:b1in .2s {sp(t)} forwards, b1out .2s {sp(1.75)} forwards"></i>' for h, t in ((18, .3), (34, .55), (52, .8), (68, 1.05)))
    lv += f'<i style="height:94%; animation:b1in .2s {sp(1.3)} forwards, b1out .2s {sp(1.75)} forwards"></i>'   # 한도 근처
    lv += f'<i style="height:56%; animation-delay:{sp(1.75)}"></i>'                                            # 요약 뒤
    gauge = (f'<div class="b1gg"><small>컨텍스트 사용량</small><div class="g">{lv}<em>한도</em></div>'
             f'<b style="animation-delay:{sp(1.3)}">자동 요약<br/>앞 지시가 빠짐</b></div>')
    eye = '<div class="b1ey"><span>사람이 본 줄</span><b>첫 줄 · 마지막 줄</b></div>'
    return (f'<div class="b1al"><div class="lft">{term}</div><div class="rgt">{gauge}{eye}</div></div>'
            f'<div class="b1alb" style="--d:3.0s">모델 밖에서 규칙 · 막기 · 확인을 설계 = 하네스 엔지니어링</div>')


CSS += """
  /* 1장 · Lost in the Middle (b1lf) */
  .b1lf{display:grid; grid-template-columns:470px 1fr; gap:34px; align-items:center;}
  .b1lf figure{margin:0; border:1px solid #E2E5EA; border-radius:14px; background:#fff; padding:12px;}
  .b1lf img{width:100%; display:block;} .b1lf figcaption{font-size:13px; color:#5A6B80; margin-top:6px;}
  .b1lf h4{margin:0 0 12px; font-size:20px; color:#16233A;}
  .b1lf .r{display:flex; justify-content:space-between; align-items:center; padding:12px 16px; border-radius:12px; margin-bottom:8px; font-size:17px; font-weight:700; opacity:0; animation:b1in .3s var(--d) forwards;}
  .b1lf .r b{font-size:24px;} .b1lf .r.ok{background:#E6F4EC; color:#1E7B45;} .b1lf .r.ng{background:#FDECEA; color:#C0392B;} .b1lf .r.mu{background:#F4F6F9; color:#5A6B80;}
  .b1lf p{margin:14px 0 0; font-size:17px; font-weight:800; color:#C0392B; opacity:0; animation:b1in .3s var(--d) forwards;}
  /* 1장 · 에이전트만의 한계 (b1al) */
  .b1al{display:grid; grid-template-columns:1fr 230px; gap:22px; align-items:stretch;}
  .b1al2 .tx{font-size:14.5px; line-height:1.75; min-height:0;}
  .b1al2 .l.sys{color:#7FB2F0;} .b1al2 .l.bad{color:#FF8A80;} .b1al2 .l.seen,.b1al2 .rq.seen{outline:2px solid #4A86E8; outline-offset:2px; border-radius:4px;}
  .b1al2 .l u{background:#F28C28;} .b1al2 .l.bad u,.b1al2 .l.seen u{background:#FF8A80;} .b1al2 .l.sys u{background:#7FB2F0;}
  .b1gg{display:flex; flex-direction:column; align-items:center; gap:8px;}
  .b1gg small{font-size:14px; font-weight:800; color:#5A6B80;}
  .b1gg .g{position:relative; width:90px; height:230px; border:2px solid #16233A; border-radius:12px; background:#F4F6F9; overflow:hidden;}
  .b1gg .g i{position:absolute; left:0; right:0; bottom:0; background:#1F3A5F; opacity:0; animation:b1in .2s forwards;}
  .b1gg .g i:nth-child(5){background:#C0392B;} .b1gg .g i:nth-child(6){background:#7FB2F0;}
  .b1gg .g em{position:absolute; left:0; right:0; top:8px; border-top:3px dashed #C0392B; font-style:normal; font-size:11px; font-weight:800; color:#C0392B; text-align:center;}
  .b1gg b{font-size:14px; color:#C0392B; text-align:center; line-height:1.4; opacity:0; animation:b1in .3s forwards;}
  .b1ey{margin-top:18px; border:2px solid #4A86E8; border-radius:12px; padding:10px; text-align:center;}
  .b1ey span{display:block; font-size:13px; font-weight:800; color:#2F5FB3;} .b1ey b{font-size:16px; color:#16233A;}
  .b1alb{margin-top:14px; background:#F28C28; color:#fff; font-size:17px; font-weight:800; text-align:center; border-radius:24px; padding:11px; opacity:0; animation:b1in .35s var(--d) forwards;}
  @media print{.b1lf .r,.b1lf p,.b1gg .g i,.b1gg b,.b1alb{opacity:1; animation:none}}
"""


def orchestra():
    """멀티에이전트 오케스트레이션 — 왼쪽 메인 에이전트 터미널: Task 셋을 한꺼번에 보내고 줄마다 「실행 중 → 완료」로 바뀜 → 검토 Agent → 결과.
    오른쪽 에이전트별 컨텍스트 계기판이 같은 때 차오름(조사 셋은 동시에 · 메인은 요약만 · 검토는 원본 + 결과만).
    도구 횟수 · 토큰 수는 예 (화면 제목 줄에 표시)."""
    sp = _sp()
    def task(t0, t1, name, done):
        return (f'<div class="l tool b1ot"><span class="run" style="animation:b1in .15s {sp(t0)} forwards, b1out .1s {sp(t1)} forwards">'
                f'● Task({name}) · 실행 중…</span><span class="ok" style="animation:b1in .2s {sp(t1)} forwards">● Task({name}) ⎿ {done}</span></div>')
    body = ('<div class="rq">&gt; 11/3 · 11/5 · 11/10 회의록 정리하고 검토까지 해 줘</div>'
            f'<div class="l dot" style="animation-delay:{sp(.2)}">● 회의록 3개를 Sub Agent 셋에 나눠 맡김</div>'
            + task(.5, 1.6, "11/3 회의록 정리", "완료 · 도구 4번 · 9.8k") + task(.5, 1.9, "11/5 회의록 정리", "완료 · 도구 3번 · 8.1k")
            + task(.5, 2.1, "11/10 회의록 정리", "완료 · 도구 4번 · 9.2k")
            + f'<div class="l dot" style="animation-delay:{sp(2.3)}">● 요약 3개를 합쳐 할 일 표 작성</div>'
            + task(2.6, 3.3, "검토 · notes-checker", "통과 · 원본과 대조 7건")
            + f'<div class="l done" style="animation-delay:{sp(3.5)}">✓ 할 일 7개 · 기한 미정 2 · 검토 통과</div>')
    term = (f'<div class="b1tm b1or"><div class="tb"><s></s><s></s><s></s><span>Claude Code · 메인 에이전트 · 예</span></div>'
            f'<div class="tx">{body}</div></div>')
    def gauge(name, h, t0, t1, col):
        return (f'<div class="gg"><div class="g"><i style="background:{col}; --h:{h}%; animation:b1fill {sp(t1 - t0)} {sp(t0)} ease-out forwards"></i></div>'
                f'<b>{name}</b></div>')
    gs = (gauge("메인", 22, 2.1, 2.6, "#1F3A5F") + gauge("조사 1", 58, .5, 1.6, "#4A86E8") + gauge("조사 2", 50, .5, 1.9, "#4A86E8")
          + gauge("조사 3", 55, .5, 2.1, "#4A86E8") + gauge("검토", 40, 2.6, 3.3, "#F28C28"))
    side = (f'<div class="b1og"><small>에이전트마다 따로 가진 컨텍스트</small><div class="gs">{gs}</div>'
            f'<p style="animation-delay:{sp(3.6)}">메인은 요약만 받음 · 조사 셋은 동시에 · 검토는 다른 머리</p></div>')
    return f'<div class="b1oc">{term}{side}</div>'


CSS += """
  /* 1장 · 멀티에이전트 오케스트레이션 (b1oc) */
  .b1oc{display:grid; grid-template-columns:1fr 380px; gap:24px; align-items:stretch; margin-top:4px;}
  .b1or .tx{font-size:15px; line-height:2; min-height:330px;}
  .b1ot{position:relative; height:30px; opacity:1 !important; animation:none !important;}
  .b1ot span{position:absolute; left:0; top:0; opacity:0;} .b1ot .run{color:#A9A49A;} .b1ot .ok{color:#8FD19E;}
  .b1og{border:1px solid #E2E5EA; border-radius:14px; background:#fff; padding:16px; display:flex; flex-direction:column; gap:12px;}
  .b1og small{font-size:14px; font-weight:800; color:#5A6B80;}
  .b1og .gs{display:grid; grid-template-columns:repeat(5,1fr); gap:10px; flex:1;}
  .b1og .gg{display:flex; flex-direction:column; align-items:center; gap:6px;}
  .b1og .g{position:relative; width:46px; flex:1; min-height:210px; border:2px solid #16233A; border-radius:10px; background:#F4F6F9; overflow:hidden;}
  .b1og .g i{position:absolute; left:0; right:0; bottom:0; height:0;}
  @keyframes b1fill{to{height:var(--h)}}
  .b1og .gg b{font-size:13.5px; color:#16233A;}
  .b1og p{margin:0; font-size:14.5px; font-weight:700; color:#16233A; line-height:1.5; opacity:0; animation:b1in .3s forwards;}
  @media print{.b1ot .ok,.b1og p{opacity:1; animation:none} .b1og .g i{height:var(--h); animation:none}}
"""


def orchestra_term(tasks, req, tail=(), head="Claude Code · 메인 에이전트 · 예"):
    """메인 에이전트 터미널 — tasks: (시작, 끝, 이름, 완료 글) · 동시에 「실행 중 → 완료」 · tail: (시각, 종류, 글)."""
    sp = _sp()
    body = f'<div class="rq">&gt; {req}</div>'
    body += f'<div class="l dot" style="animation-delay:{sp(.2)}">● Sub Agent {len(tasks)}개에 나눠 맡김</div>'
    for t0, t1, name, done in tasks:
        body += (f'<div class="l tool b1ot"><span class="run" style="animation:b1in .15s {sp(t0)} forwards, b1out .1s {sp(t1)} forwards">'
                 f'● Task({name}) · 실행 중…</span><span class="ok" style="animation:b1in .2s {sp(t1)} forwards">● Task({name}) ⎿ {done}</span></div>')
    for t, kind, txt in tail:
        body += f'<div class="l {kind}" style="animation-delay:{sp(t)}">{txt}</div>'
    return (f'<div class="b1tm b1or"><div class="tb"><s></s><s></s><s></s><span>{head}</span></div>'
            f'<div class="tx">{body}</div></div>')


def closing():
    """마무리 — 한 번에 잘 만들 수도 있지만 결국 피드백으로 키운다. 아래 고리 셋 + 주마다 줄어드는 수정 요청 막대(모양만 · 숫자 없음)."""
    steps = [("결과를 본다", "할 일 표 · 화면 · 테스트"), ("고칠 것을 말한다", "「기한 지어내지 마」"), ("하네스에 한 줄", "CLAUDE.md · Skill · Hook · Agent")]
    st = "".join(f'<div class="s" style="--d:{.9 + .3 * i:.1f}s"><b>{a}</b><span>{b}</span></div>' + ('<i style="--d:{:.1f}s">→</i>'.format(1.05 + .3 * i) if i < 2 else "")
                 for i, (a, b) in enumerate(steps))
    bars = "".join(f'<u style="--h:{h}%; --d:{1.9 + .12 * k:.2f}s"></u>' for k, h in enumerate((92, 74, 60, 44, 32, 22, 16)))
    return ('<div class="b1end"><p class="a" style="--d:.2s">하네스는 한 번에 잘 만들어질 수도 있다</p>'
            '<p class="b" style="--d:.5s">그래도 결국 피드백으로 계속 키운다</p>'
            f'<div class="loop">{st}<em style="--d:1.7s">↺ 다음 실행</em></div>'
            f'<div class="gr"><div class="bars">{bars}</div><small>주마다 사람이 하는 수정 요청 · 하네스가 늘수록 줄어듦</small></div></div>')


CSS += """
  /* 마무리 (b1end) */
  .b1end{display:flex; flex-direction:column; align-items:center; gap:14px; margin-top:6px;}
  .b1end p{margin:0; text-align:center; opacity:0; animation:b1in .4s var(--d) forwards;}
  .b1end .a{font-size:24px; font-weight:700; color:#8A94A3;} .b1end .b{font-size:40px; font-weight:900; color:#E07A12;}
  .b1end .loop{display:flex; align-items:center; gap:12px; margin-top:16px;}
  .b1end .s{background:#fff; border:2px solid #1F3A5F; border-radius:14px; padding:12px 20px; text-align:center; opacity:0; animation:b1in .3s var(--d) forwards;}
  .b1end .s b{display:block; font-size:19px; color:#16233A;} .b1end .s span{font-size:14px; color:#5A6B80;}
  .b1end .loop i{font-style:normal; font-size:24px; font-weight:900; color:#F28C28; opacity:0; animation:b1in .3s var(--d) forwards;}
  .b1end .loop em{font-style:normal; font-size:16px; font-weight:800; color:#1E7B45; opacity:0; animation:b1in .3s var(--d) forwards;}
  .b1end .gr{display:flex; flex-direction:column; align-items:center; gap:6px; margin-top:10px;}
  .b1end .bars{display:flex; align-items:flex-end; gap:10px; height:90px;}
  .b1end .bars u{width:34px; height:var(--h); background:#C0392B; opacity:0; border-radius:5px 5px 0 0; animation:b1in .3s var(--d) forwards;}
  .b1end .gr small{font-size:14px; font-weight:700; color:#5A6B80;}
  @media print{.b1end p,.b1end .s,.b1end .loop i,.b1end .loop em,.b1end .bars u{opacity:1; animation:none}}
"""


def agent_ctx():
    """에이전트의 컨텍스트 — Claude Code /context 모양. 항목별 막대가 차례로 쌓이고 오른쪽 합계가 늘어남.
    값: posco-dx 직접 실측 한 세션(2026.10.14 · hx.CTX_STEPS) 을 항목별로 묶음 — 시작 전부터 31.6천 · 요청 2.6천 · 도구 결과 11.3천 ·
    Claude 출력 7.8천 · Sub Agent 요약 0.5천 = 53.8천. MCP 5개는 이 세션엔 없음(연결하면 +5.5만 · 점선)."""
    from anim import SPEED
    sp = lambda x: f"{x * SPEED:.2f}s"  # noqa: E731
    rows = [("시작 전부터", "시스템 프롬프트 · Claude Code 기본 지침", 8.7, "#1F3A5F"),
            ("시작 전부터", "도구 정의 · Read · Edit · Bash · Agent …", 22.2, "#1F3A5F"),
            ("시작 전부터", "CLAUDE.md · Skill 목록 · Agent 목록", 0.7, "#1F3A5F"),
            ("대화", "사용자 요청", 2.6, "#9AA5B1"),
            ("작업하며", "도구 결과 · 파일 · 테스트 · 명령 출력", 11.3, "#F28C28"),
            ("작업하며", "Claude 출력 · 코드 · 보고", 7.8, "#4B5D73"),
            ("작업하며", "Sub Agent · 요약만 돌아옴", 0.5, "#F6B26B")]
    MAX = 22.2
    body, total = "", 0.0
    for i, (grp, name, v, col) in enumerate(rows):
        t = .3 + .32 * i
        total += v
        w = max(v / MAX * 100, 1.5)
        body += (f'<div class="r" style="animation-delay:{sp(t)}"><em>{grp}</em><span>{name}</span>'
                 f'<div class="bar"><i style="background:{col}; --w:{w:.0f}%; animation:b1grow {sp(.4)} {sp(t)} ease-out forwards"></i></div>'
                 f'<b>{v:g}천</b></div>')
    body += (f'<div class="r ghost" style="animation-delay:{sp(2.7)}"><em>연결하면</em><span>MCP 서버 5개 · 도구 정의</span>'
             f'<div class="bar dash"></div><b>+5.5만</b></div>')
    tot = "".join(f'<strong style="animation:b1in .1s {sp(.3 + .32 * i)} forwards{", b1out .1s " + sp(.3 + .32 * (i + 1)) + " forwards" if i < 6 else ""}">{t:.1f}천</strong>'
                  for i, t in enumerate([8.7, 30.9, 31.6, 34.2, 45.5, 53.3, 53.8]))
    side = (f'<div class="sd"><small>이 세션 합계</small><div class="tot">{tot}</div>'
            f'<p style="animation-delay:{sp(2.9)}">말 한마디 전에 이미 3.2만</p><p style="animation-delay:{sp(3.1)}">가장 많이 쌓이는 것 · 도구 결과</p>'
            f'<p style="animation-delay:{sp(3.3)}">MCP 를 붙이면 시작부터 +5.5만</p></div>')
    return (f'<div class="b1ax"><div class="b1tm"><div class="tb"><s></s><s></s><s></s><span>/context · 한 세션 실측 예</span></div>'
            f'<div class="tx">{body}</div></div>{side}</div>')


CSS += """
  /* 1장 · 에이전트의 컨텍스트 (b1ax) */
  .b1ax{display:grid; grid-template-columns:1fr 250px; gap:22px; align-items:center; margin-top:6px;}
  .b1ax .tx{font-family:inherit; line-height:1.4; display:flex; flex-direction:column; gap:9px; padding:18px;}
  .b1ax .r{display:grid; grid-template-columns:78px 300px 1fr 64px; gap:10px; align-items:center; opacity:0; animation:b1in .25s forwards;}
  .b1ax .r em{font-style:normal; font-size:12.5px; font-weight:800; color:#B9B5AC;}
  .b1ax .r span{font-size:14.5px; color:#E8E4DA;}
  .b1ax .bar{height:16px; background:#2A2926; border-radius:4px; overflow:hidden;}
  .b1ax .bar i{display:block; height:100%; width:0;}
  @keyframes b1grow{to{width:var(--w)}}
  .b1ax .bar.dash{border:2px dashed #8A8578; background:transparent;}
  .b1ax .r b{font-family:var(--mono,monospace); font-size:14px; color:#F2A97E; text-align:right;}
  .b1ax .r.ghost span,.b1ax .r.ghost b{color:#8A8578;}
  .b1ax .sd{text-align:center;} .b1ax .sd small{font-size:15px; font-weight:800; color:#5A6B80;}
  .b1ax .tot{position:relative; height:66px;} .b1ax .tot strong{position:absolute; left:0; right:0; font-size:46px; color:#E07A12; opacity:0;}
  .b1ax .sd p{margin:10px 0 0; font-size:15.5px; font-weight:700; color:#16233A; background:#F4F6F9; border-radius:10px; padding:9px; opacity:0; animation:b1in .3s forwards;}
  @media print{.b1ax .r,.b1ax .sd p,.b1ax .tot strong:last-child{opacity:1; animation:none} .b1ax .bar i{width:var(--w); animation:none}}
"""
