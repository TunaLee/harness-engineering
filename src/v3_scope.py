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


def scope_merge():
    """겹칠 때 — 왼쪽 CLAUDE.md 는 모두 컨텍스트에 차례로 쌓임 · 어긋난 두 줄에 표시. 오른쪽 settings 는 위가 이김."""
    mem = [("회사 CLAUDE.md", "고객 정보는 밖으로 보내지 않는다", ""),
           ("~/.claude/CLAUDE.md", "결과는 바탕화면에 저장", "x"),
           ("team_board/CLAUDE.md", "결과는 out/ 에 저장", "x"),
           ("CLAUDE.local.md", "답은 짧게", "")]
    left = "".join(f'<div class="scK {c} scIn" {_d(.3 + i * .4)}><u>{n}</u><span>{t}</span></div>' for i, (n, t, c) in enumerate(mem))
    st = [("회사 · managed", "설정 없음", "none"), ("나만 · settings.local.json", '"model": "opus"', "win"),
          ("프로젝트 · .claude/settings.json", '"model": "sonnet"', "lose"), ("전역 · ~/.claude/settings.json", '"model": "haiku"', "lose")]
    right = "".join(f'<div class="scS {c} scIn" {_d(.3 + i * .4)}><u>{n}</u><code>{v}</code></div>' for i, (n, v, c) in enumerate(st))
    return f'''<div class="scG">
  <div class="scCol"><h4>CLAUDE.md · 모두 읽음</h4><div class="scCtx"><div class="scCap">컨텍스트 · 읽는 순서</div>{left}</div>
    <div class="scV bad scIn" {_d(2.1)}>전역 · 프로젝트 두 줄이 어긋남 → 어느 쪽을 따를지 모름</div>
    <div class="scV ok scIn" {_d(2.6)}>저장 위치는 프로젝트 한 곳에만</div></div>
  <div class="scCol"><h4>settings.json · 위가 이김</h4><div class="scLad"><div class="scCap">위일수록 우선</div>{right}</div>
    <div class="scV ok scIn" {_d(2.1)}>적용 · "model": "opus" (나만)</div>
    <div class="scV mid scIn" {_d(2.6)}>allow · deny 목록은 합쳐짐</div></div>
</div>'''


def slides():
    return [
        light("하네스 적용 범위", scope_map()
              + note("두는 곳", "팀 규칙 → 프로젝트 · 내 습관 → 전역 · 개인 키 · 실험 → 나만") + src(SET, MEM), T),
        light("범위 충돌 처리", scope_merge() + src(MEM, SET), T),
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
  .scG{display:grid; grid-template-columns:1fr 1fr; gap:28px;}
  .scCol h4{margin:0 0 10px; font-size:19px; color:#16233A;}
  .scCap{font-size:12.5px; font-weight:800; color:#8A94A3; margin-bottom:6px; letter-spacing:.02em;}
  .scCtx{background:#1E1E1E; border-radius:12px; padding:12px 14px; display:flex; flex-direction:column; gap:7px;}
  .scCtx .scCap{color:#8A8A8A;}
  .scK{display:flex; flex-direction:column; gap:2px; border-left:4px solid #6B7380; padding:5px 10px; background:#2A2A2A; border-radius:4px;}
  .scK u{text-decoration:none; font-family:var(--mono); font-size:12.5px; color:#A9A49A;} .scK span{font-size:15.5px; color:#EDEDED;}
  .scK.x{border-left-color:#FF8A80; background:#3A2626;} .scK.x span{color:#FFB4AC;}
  .scLad{background:#F4F6F9; border-radius:12px; padding:12px 14px; display:flex; flex-direction:column; gap:7px;}
  .scS{display:flex; justify-content:space-between; align-items:center; border:2px solid #D5DAE1; background:#fff; border-radius:8px; padding:9px 12px;}
  .scS u{text-decoration:none; font-family:var(--mono); font-size:13px; color:#3A4657;} .scS code{font-family:var(--mono); font-size:14px; color:#16233A;}
  .scS.none{border-style:dashed; background:transparent;} .scS.none code{color:#8A94A3;}
  .scS.win{border-color:#1E7B45; background:#EAF6EF;} .scS.win code{color:#1E7B45; font-weight:800;}
  .scS.lose code{color:#8A94A3; text-decoration:line-through;}
  .scV{margin-top:9px; font-size:15.5px; font-weight:700; border-radius:8px; padding:8px 12px;}
  .scV.bad{color:#B3261E; background:#FDECEA;} .scV.ok{color:#1E7B45; background:#EAF6EF;} .scV.mid{color:#3A4657; background:#F4F6F9;}
"""
