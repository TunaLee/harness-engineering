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
        y = 56 + i * 104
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
    s += (f'<g {d.show(pc(9.4))}><rect x="0" y="372" width="1150" height="46" rx="23" fill="{N}"/>'
          + _t(575, 395, "KV 캐시 = 모델이 읽은 글의 중간 계산 · 컨텍스트 길이 × 동시 요청 수에 비례", "tw", extra='style="font-size:16px"') + "</g>")
    return d.svg(1160, 424, s)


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
