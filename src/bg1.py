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
    q = ("질문 「보안팀 미팅 기한은?」", "q")
    a = _win("안 보여 줌", [q], "「기한 · 다음 회의 11/17」", "추측 · 지어낸 기한", False, .3)
    b = _win("다 보여 줌", [q] + [(f"회의록 {n}", "m") for n in ("10/6", "10/13", "10/20", "10/27", "11/3", "11/5", "11/10", "…")],
             "「11/3 회의 기준으로 … 」", "섞임 · 한도를 넘어 잘림", False, 2.9, over=True)
    c = _win("골라 보여 줌", [q, ("11/10 회의록", "m"), ("규칙 · 기한 없으면 「기한 미정」", "r")],
             "「기한 미정 · 근거: 언제까지인지 정하지 않음」", "근거 있는 답", True, 6.2)
    return f'<div class="b1v">{a}{b}{c}</div>'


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
