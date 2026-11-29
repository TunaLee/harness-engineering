"""2장 · 하네스 적용 범위 — 회사 · 전역 · 프로젝트 · 나만 범위를 겹친 상자로, 겹칠 때 CLAUDE.md(쌓임) · settings(위가 이김).

근거 — Claude Code 문서 memory(「All discovered files are concatenated into context rather than overriding each other」 ·
「if two instructions contradict each other, Claude may pick one arbitrarily」) · settings(precedence: managed > local > shared project > user).
"""
from deck import light
from hx import note
from stats_hx import src

T = "2장"
MEM = ("Claude Code 문서 · memory", "https://code.claude.com/docs/en/memory")
SET = ("Claude Code 문서 · settings", "https://code.claude.com/docs/en/settings")


def _d(x):
    return f'style="--d:{x:.1f}s"'


def scope_map():
    """회사 띠 아래 내 PC · 팀원 PC. 내 PC 안에 전역 ⊃ 프로젝트 ⊃ 나만. 프로젝트 상자만 git 으로 팀원 PC 에 똑같이."""
    return f'''<div class="scM">
  <div class="scOrg scIn" {_d(.2)}><b>회사 · 관리 정책</b><code>CLAUDE.md · managed-settings.json</code><span>IT 부서가 배포 · 모든 PC · 개인이 못 바꿈</span></div>
  <div class="scPcs">
    <div class="scPc"><h4>내 PC</h4>
      <div class="scU scIn" {_d(.7)}><div class="scH"><b>전역 · ~/.claude/</b><span>내 모든 프로젝트</span></div><code>CLAUDE.md · settings.json · skills/ · agents/</code>
        <div class="scRow">
          <div class="scP scIn" {_d(1.2)}><div class="scH"><b>프로젝트 · team_board/</b><span>git 으로 팀 공유</span></div><code>CLAUDE.md · .claude/ · .mcp.json</code>
            <div class="scL scIn" {_d(1.7)}><div class="scH"><b>나만 · 이 프로젝트</b><span>git 에 안 올림</span></div><code>CLAUDE.local.md · .claude/settings.local.json</code></div>
          </div>
          <div class="scO scIn" {_d(2.1)}><b>다른 프로젝트</b><span>website/</span><em>전역만 적용</em></div>
        </div>
      </div>
    </div>
    <div class="scGit scIn" {_d(2.5)}><i></i><b>git</b><i></i></div>
    <div class="scPc"><h4>팀원 PC</h4>
      <div class="scU mate scIn" {_d(2.5)}><div class="scH"><b>팀원 ~/.claude/</b><span>팀원 것 · 나와 다름</span></div>
        <div class="scP scIn" {_d(2.8)}><div class="scH"><b>team_board/ · clone</b><span>나와 같은 내용</span></div><code>CLAUDE.md · .claude/ · .mcp.json</code></div>
      </div>
    </div>
  </div>
</div>'''


C = {"회사": "#9AA3B0", "전역": "#4A86E8", "프로젝트": "#F28C28", "나만": "#1E7B45"}


def ctx_parts():
    """Claude 가 작업할 때 — 왼쪽 컨텍스트 창(칸이 차례로 참) · 오른쪽 모델 밖 Hook 이 도구 호출을 막는 터미널."""
    groups = [("기본 지침 · 도구 정의", "항상", "#5A6B80", 10, .2), ("CLAUDE.md", "항상", "#F28C28", 4, 1.0),
              ("Skill · Agent 설명", "이름만", "#8E6CD8", 3, 1.5), ("대화 · 도구 결과", "쌓임", "#3FA66B", 16, 2.0),
              ("Skill 본문", "호출될 때", "#5B3FB0", 6, 3.1)]
    cells, leg, k = "", "", 0
    for name, when, col, n, t0 in groups:
        for i in range(n):
            cells += f'<i style="background:{col}; --d:{t0 + i * .04:.2f}s" class="scIn"></i>'
            k += 1
        leg += f'<div class="scLg scIn" {_d(t0)}><s style="background:{col}"></s><b>{name}</b><em>{when}</em></div>'
    cells += '<i class="free"></i>' * (60 - k)
    lines = [(3.7, "dot", "● 11/3 회의록 오타를 고칠게", "판단"), (4.0, "tool", "  ⎿ update_meeting 11/3", "도구"),
             (4.3, "x", "  ⎿ Hook guard.py → 차단", "Hook"), (4.7, "dot", "● 원본 대신 out/ 에 정리본 저장", "판단")]
    body = '<div class="rq">&gt; 11/3 회의록 오타 고쳐 줘</div>' + "".join(
        f'<div class="l {c}" style="animation-delay:{t:.1f}s">{x}<u>{g}</u></div>' for t, c, x, g in lines)
    term = f'<div class="b1tm"><div class="tb"><s></s><s></s><s></s><span>Claude Code · team_board</span></div><div class="tx">{body}</div></div>'
    return f'''<div class="scX">
  <div><h4>부탁 · 컨텍스트에 들어가는 것 <small>예</small></h4>
    <div class="scW"><div class="scGrid">{cells}</div><div class="scLgs">{leg}</div></div></div>
  <div><h4>강제 · 모델 밖 코드</h4>{term}</div>
</div>'''


def scope_merge():
    """겹칠 때 — 왼쪽 CLAUDE.md 는 범위 색 줄이 한 컨텍스트에 모두 쌓임 · 어긋난 두 줄 표시. 오른쪽 settings 카드가 위로 덮임."""
    mem = [("회사", "고객 정보 외부 전송 금지", ""), ("전역", "결과는 바탕화면에", "x"),
           ("프로젝트", "결과는 out/ 에", "x"), ("나만", "답은 짧게", "")]
    left = "".join(f'<div class="scK {c} scIn" {_d(.3 + i * .45)}><u style="background:{C[n]}">{n}</u><span>{t}</span></div>'
                   for i, (n, t, c) in enumerate(mem))
    pile = [("전역", "haiku"), ("프로젝트", "sonnet"), ("나만", "opus")]
    lose = [' class="lose" style="--l:1.0s"', ' class="lose" style="--l:1.6s"', ""]
    cards = "".join(f'<div class="scC scDrop" style="--d:{.4 + i * .6:.1f}s; top:{132 - i * 54}px; left:{i * 26}px; '
                    f'border-color:{C[n]}; z-index:{i + 1}"><u style="background:{C[n]}">{n}</u>'
                    f'<em{lose[i]}>"model": "{v}"</em></div>'
                    for i, (n, v) in enumerate(pile))
    return f'''<div class="scG">
  <div class="scCol"><h4>CLAUDE.md · 전부 합쳐짐</h4>
    <div class="scCtx"><div class="scCap">컨텍스트</div>{left}
      <div class="scQ scIn" {_d(2.3)}>둘 중 아무거나 따름</div></div></div>
  <div class="scCol"><h4>settings.json · 위가 이김</h4>
    <div class="scPile"><div class="scC none scIn" {_d(.2)}><u style="background:{C["회사"]}">회사</u><span>비어 있음 · 있으면 맨 위</span></div>
      <div class="scStack">{cards}</div>
      <div class="scWin scIn" {_d(2.4)}>적용 · <b>opus</b></div></div></div>
</div>'''


def slides():
    return [
        light("하네스 적용 범위", scope_map()
              + note("두는 곳", "팀 규칙 → 프로젝트 · 내 습관 → 전역 · 개인 키 · 실험 → 나만") + src(SET, MEM), T),
        light("Claude가 작업할 때 참고하는 것", ctx_parts()
              + note("Skill · Agent", "평소엔 이름 · 설명만 · 본문은 호출될 때 들어감"), T),
        light("범위 충돌 처리", scope_merge()
              + note("겹치지 않게", "같은 규칙은 한 범위에만 · allow · deny 목록은 범위끼리 합쳐짐") + src(MEM, SET), T),
    ]


CSS = """
  /* 2장 · 하네스 적용 범위 (sc) */
  .scIn{opacity:0; animation:scIn .45s var(--d) forwards;}
  @keyframes scIn{from{opacity:0; transform:translateY(6px)} to{opacity:1; transform:none}}
  @media print{.scIn{opacity:1; animation:none}}
  .scM{display:flex; flex-direction:column; gap:12px;}
  .scM code{font-family:var(--mono); font-size:13px; color:#3A4657; background:rgba(255,255,255,.7); border-radius:6px; padding:2px 7px; align-self:flex-start;}
  .scH{display:flex; align-items:baseline; gap:10px;} .scH b{font-size:16px;} .scH span{font-size:13px; color:#5A6B80;}
  .scOrg{display:flex; align-items:center; gap:14px; border:2px dashed #9AA3B0; border-radius:12px; padding:9px 16px; background:#F4F6F9;}
  .scOrg b{font-size:16px; color:#16233A;} .scOrg span{font-size:13px; color:#5A6B80; margin-left:auto;}
  .scPcs{display:grid; grid-template-columns:1.55fr 70px 1fr; gap:0; align-items:stretch;}
  .scPc h4{margin:0 0 6px; font-size:15px; color:#16233A;}
  .scU{display:flex; flex-direction:column; gap:7px; border:2px solid #4A86E8; background:#EEF4FD; border-radius:14px; padding:10px 12px;}
  .scU > .scH b{color:#2F67C2;} .scU.mate{border-color:#9AA3B0; background:#F4F6F9;} .scU.mate > .scH b{color:#5A6B80;}
  .scRow{display:grid; grid-template-columns:1fr 150px; gap:10px; margin-top:4px;}
  .scP{display:flex; flex-direction:column; gap:7px; border:2px solid #F28C28; background:#FFF4E8; border-radius:12px; padding:10px 12px;}
  .scP > .scH b{color:#C76A12;}
  .scL{display:flex; flex-direction:column; gap:6px; border:2px solid #1E7B45; background:#EAF6EF; border-radius:10px; padding:8px 10px; margin-top:4px;}
  .scL > .scH b{color:#1E7B45; font-size:15px;}
  .scO{display:flex; flex-direction:column; justify-content:center; gap:4px; border:2px dashed #9AB8EC; border-radius:12px; padding:10px; text-align:center;}
  .scO b{font-size:14px; color:#2F67C2;} .scO span{font-family:var(--mono); font-size:13px; color:#3A4657;} .scO em{font-style:normal; font-size:12.5px; color:#5A6B80;}
  .scGit{display:flex; align-items:center; justify-content:center; gap:4px; padding-top:150px;}
  .scGit i{flex:1; border-top:3px dotted #F28C28;} .scGit b{font-family:var(--mono); font-size:13px; color:#fff; background:#F28C28; border-radius:6px; padding:2px 6px;}
  .scU.mate .scP{margin-top:34px;}
  .scX{display:grid; grid-template-columns:1.2fr 1fr; gap:26px; align-items:start;}
  .scX h4,.scCol h4{margin:0 0 10px; font-size:19px; color:#16233A;} .scX h4 small{font-size:13px; color:#8A94A3; font-weight:600;}
  .scW{display:flex; gap:16px; align-items:flex-start;}
  .scGrid{display:grid; grid-template-columns:repeat(10, 32px); gap:5px; background:#F4F6F9; border-radius:12px; padding:12px;}
  .scGrid i{width:32px; height:32px; border-radius:5px;} .scGrid i.free{border:1.5px dashed #C9D0DA;}
  .scLgs{display:flex; flex-direction:column; gap:14px; padding-top:8px;}
  .scLg{display:grid; grid-template-columns:16px auto; column-gap:8px; align-items:center;}
  .scLg s{width:16px; height:16px; border-radius:4px; grid-row:span 2;} .scLg b{font-size:17px; color:#16233A;} .scLg em{font-style:normal; font-size:14px; color:#5A6B80;}
  .scX .b1tm .tx{min-height:250px; font-size:14.5px;}
  .b1tm .l.x{color:#FF8A80; font-weight:700;} .b1tm .l.x u{background:#FF8A80;}
  .scG{display:grid; grid-template-columns:1fr 1fr; gap:34px;}
  .scCtx{background:#1E1E1E; border-radius:12px; padding:14px 16px; display:flex; flex-direction:column; gap:9px; min-height:300px;}
  .scCap{font-size:12.5px; font-weight:800; color:#8A8A8A; letter-spacing:.02em;}
  .scK{display:flex; align-items:center; gap:12px; padding:8px 10px; background:#2A2A2A; border-radius:8px; border:2px solid transparent;}
  .scK u,.scC u{text-decoration:none; font-size:13px; font-weight:800; color:#fff; border-radius:6px; padding:2px 9px; flex:none;}
  .scK span{font-size:18px; color:#EDEDED;}
  .scK.x{animation:scIn .45s var(--d) forwards, scBad .3s 2.1s forwards;}
  @keyframes scBad{to{border-color:#FF8A80; background:#3A2626;}}
  .scQ{align-self:flex-start; font-size:15px; font-weight:800; color:#1C1B19; background:#FF8A80; border-radius:8px; padding:5px 12px; margin-top:4px;}
  .scPile{display:flex; flex-direction:column; gap:12px; min-height:300px;}
  .scStack{position:relative; height:226px;}
  .scC{display:flex; align-items:center; gap:12px; border:2.5px solid; background:#fff; border-radius:12px; padding:0 16px; height:64px; width:360px; box-shadow:0 4px 12px rgba(22,35,58,.12);}
  .scC em{font-style:normal; font-family:var(--mono); font-size:18px; color:#16233A; font-weight:700;}
  .scStack .scC{position:absolute;}
  .scC em.lose{animation:scLose .3s var(--l) forwards;}
  @keyframes scLose{to{color:#A9B0BB; text-decoration:line-through;}}
  .scC.none{border:2px dashed #9AA3B0; background:transparent; box-shadow:none; height:48px;} .scC.none span{font-size:15px; color:#8A94A3;}
  .scDrop{opacity:0; animation:scDrop .5s var(--d) forwards;}
  @keyframes scDrop{from{opacity:0; transform:translateY(-40px)} to{opacity:1; transform:none}}
  @media print{.scDrop{opacity:1; animation:none}}
  .scWin{align-self:flex-start; font-size:17px; font-weight:800; color:#1E7B45; background:#EAF6EF; border-radius:8px; padding:7px 14px;} .scWin b{font-family:var(--mono);}
"""
