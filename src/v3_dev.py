"""3장 직접 만들기 — 팀 업무 협업 툴(labs/team_board) 실습 장 · 7장은 기획자 · 리더 · 개발자 Agent 와 dev-flow Skill 로 멀티에이전트 오케스트레이션.

화면은 실제 캡처(docs/img/team_board_start · done), 터미널 출력은 실제로 돌린 결과, 파일 내용은 labs/team_board/solution 에서 읽는다.
"""
from pathlib import Path

import bg1
from deck import lab, light
from hx import code, esc, note, table as hx_table

T = "3장"   # 실제 꼬리표는 vibe3 가 장마다 다시 붙임
LAB = Path(__file__).resolve().parent.parent / "labs" / "team_board"
SOL = LAB / "solution"
sp = bg1._sp()


def _read_lab(p, start, n=None):
    """labs/team_board 파일에서 start 로 시작하는 줄부터 (n 줄)."""
    lines = (SOL.parent / p).read_text(encoding="utf-8").splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith(start))
    return "\n".join(lines[i:i + n] if n else lines[i:]).strip()


def _read(p, a=None, b=None):
    lines = (SOL / p).read_text(encoding="utf-8").splitlines()
    return "\n".join(lines[a:b])


def _shot(img, cap, cls=""):
    return f'<figure class="v3dS {cls}"><img src="img/{img}" alt="{cap}"/><figcaption>{cap}</figcaption></figure>'


def _annot(img, alt, boxes):
    """공식 화면 캡처 위에 번호 상자가 차례로 켜진다 (vibe-coding 1-2 와 같은 방식). boxes: (번호, left, top, width, height) %."""
    b = "".join(f'<div class="v3dB2" style="--d:{.4 + i * .7:.1f}s; left:{l}%; top:{t}%; width:{w}%; height:{h}%"><em>{n}</em></div>'
                for i, (n, l, t, w, h) in enumerate(boxes))
    return f'<figure class="v3dN"><div class="v3dNw"><img src="img/{img}" alt="{alt}"/>{b}</div></figure>'


def _go(text, url):
    return f'<a class="dl" href="{url}" target="_blank" rel="noopener">{text}</a>'


def _step(i, name, left, rows, src_line="", tag="화면"):
    tiles = "".join(f'<span><b>{k}</b>{v}</span>' for k, v in rows)
    return light(f"실습 2 · {i}단계 {name}", f'<div class="v3dP"><div>{left}</div><div class="v3dPr">{tiles}</div></div>'
                 + (note(tag, src_line) if src_line else ""), T)


VSURL = "https://code.visualstudio.com/download"
EXTURL = "https://marketplace.visualstudio.com/items?itemName=anthropic.claude-code"
DLURL = "https://tunalee.github.io/harness-engineering/dl/team_board.zip"
CC_SETUP = ("Claude Code 문서 · Advanced setup", "https://code.claude.com/docs/en/setup")
CC_TROUBLE = ("Claude Code 문서 · Troubleshoot installation", "https://code.claude.com/docs/en/troubleshoot-install")
# Windows 설치 · 확인 · 로그인 — 공식 문서 명령 그대로 (평택대 덱과 같은 장)
WIN_INSTALL = ("irm https://claude.ai/install.ps1 | iex      # ① 설치 · 진행 표시 없음 · 관리자 권한 필요 없음\n"
               "claude --version                             # ② 새 창에서 · 버전 번호가 나오면 성공\n"
               "claude                                       # ③ 실습 폴더에서 · 처음엔 브라우저 로그인")
WIN_PATH = ("$currentPath = [Environment]::GetEnvironmentVariable('PATH', 'User')\n"
            "[Environment]::SetEnvironmentVariable('PATH', \"$currentPath;$env:USERPROFILE\\.local\\bin\", 'User')")


def _win_slides():
    import viz2
    from stats_hx import src
    return [
        light("Claude Code 설치 · Windows", code("PowerShell · 시작 → PowerShell · 줄 앞에 PS C:\\ 표시", esc(WIN_INSTALL))
              + viz2.tiles([("CMD 라면", "curl -fsSL https://claude.ai/install.cmd -o install.cmd &amp;&amp; install.cmd &amp;&amp; del install.cmd"),
                            ("조건", "Windows 10 1809 이상 · 메모리 4GB 이상 · 무료 플랜 불가")], 2)
              + src(CC_SETUP), T),
        light("설치 문제 해결 · Windows", viz2.maprows([
            ("「'claude' is not recognized」", "새 PowerShell 창 · 그래도 안 되면 PATH 추가(아래) · VS Code 는 다시 열기", ""),
            ("「'irm' is not recognized」", "CMD 에서 실행함 → PowerShell 에서 다시", ""),
            ("「'&amp;&amp;' is not a valid statement separator」", "PowerShell 에서 CMD 명령 → CMD 에서 실행", ""),
            ("Git for Windows 없음", "명령은 PowerShell 로 실행 · Bash 도구를 쓰려면 설치 (권장)", "")], "증상", "해결")
              + code("PowerShell · PATH 에 설치 폴더 추가 (한 번만)", esc(WIN_PATH))
              + src(CC_TROUBLE, CC_SETUP), T),
    ]


def _files_slide():
    site = "https://tunalee.github.io/harness-engineering/dl/"
    repo = "https://github.com/TunaLee/harness-engineering/tree/main/labs"
    def row(f, where, what):
        return (f'<a class="v3dLf" href="{site}{f}" target="_blank" rel="noopener" download>{f}</a>'
                f'<span class="v3dLw">{where}</span><span>{what}</span>'
                f'<a class="v3dLu" href="{site}{f}" target="_blank" rel="noopener">{site}{f}</a>')
    return light("실습 2 · 4단계 실습 파일 받기",
        '<div class="v3dL">' + row("team_board.zip", "3 ~ 7장", "팀 업무 협업 툴 · MCP 서버 · 테스트")
        + '</div>'
        + '<div class="v3dF"><span><b>1 · 받기</b>파일 이름 클릭</span><span><b>2 · 압축 풀기</b>바탕화면 등 아무 곳</span>'
          '<span><b>3 · 폴더 열기</b>VS Code → 폴더 열기</span><span><b>4 · 실행</b><code>python3 server.py</code></span></div>'
        + note("전체 폴더", f'<a class="dl" href="{repo}" target="_blank" rel="noopener">{repo}</a>'), T)


def setup_slides():
    """2장 실습 환경 — VS Code · 확장 · 실습 파일 · 폴더 열기 · Claude Code · 앱 실행."""
    run = bg1._term([(.3, "dot", "● 먼저 Python 이 있는지 볼게", "판단"), (.6, "tool", "  ⎿ Bash python3 --version → 없음", "도구"),
                     (.9, "dot", "● Python 3.12 설치 · 명령은 허용 뒤 실행", "확인"), (1.2, "tool", "  ⎿ 설치 끝 · Python 3.12", "도구"),
                     (1.5, "tool", "  ⎿ Bash python3 server.py · 백그라운드", "도구"),
                     (1.8, "done", "✓ 켜 뒀어. 브라우저에서 http://127.0.0.1:8800", "")], sp, head="Claude Code · team_board",
                    req="이 폴더 실행에 필요한 것 세팅하고 켜 줘")
    return [
        lab("2", "실습 환경 준비", T, "VS Code 에서 실습 폴더를 열고 Claude Code 와 협업 툴을 켠다",
            [_go("VS Code", VSURL) + " 설치 · " + _go("Claude Code 확장", EXTURL), "Claude Code 로그인 · Claude.ai 구독", _go("team_board.zip", DLURL) + " 받기 · 압축 풀기",
             "VS Code 로 폴더 열기 · 신뢰", "협업 툴 켜기 · Claude 에게 부탁 또는 터미널"],
            ["브라우저에 협업 툴 화면", "Claude Code 패널이 열림"], files=_go("team_board.zip", DLURL)),
        _step(1, "VS Code 설치", _annot("lab12_vscode_dl.webp", "VS Code 다운로드 화면", [("①", 25, 36, 30, 23), ("②", 57, 36, 30, 23)]),
              [("주소", _go("code.visualstudio.com/download", VSURL)), ("① Windows", "User Installer"), ("② macOS", ".dmg · 응용 프로그램으로 옮기기")],
              "code.visualstudio.com/download"),
        _step(2, "Claude Code 확장", _annot("lab12_market.webp", "Marketplace · Claude Code for VS Code", [("①", 20, 46, 14, 13)]),
              [("확장 보기", "macOS ⇧⌘X · Windows Ctrl+Shift+X"), ("검색", _go("Claude Code · Anthropic", EXTURL)), ("① 설치", "Install")],
              "VS Marketplace · Claude Code"),
        _step(3, "Claude Code 로그인", _annot("lab12_login.webp", "Claude Code 로그인 화면", [("①", 5.4, 26.1, 86.2, 7.6)]),
              [("열기", "편집기 오른쪽 위 Spark 아이콘"), ("① Claude.ai Subscription", "Pro · Max · Team · Enterprise 계정 → 브라우저에서 승인"),
               ("Anthropic Console", "API 사용량만큼 과금 · 회사 API 계정"), ("무료 플랜", "로그인 불가")],
              "처음 한 번 · 로그인 뒤 패널에 입력창"),
        *_win_slides(),
        _files_slide(),
        _step(5, "폴더 열기 · 신뢰", _annot("lab12_trust.webp", "폴더 신뢰 확인 창", [("①", 17, 80, 40, 8)]),
              [("열기", "File → Open Folder → team_board<br/>macOS ⌘O · Windows Ctrl+K → Ctrl+O"), ("① 신뢰", "Yes, I trust the authors"),
               ("확인", "왼쪽 탐색기에 app · server.py · MCP_도구.md")], "VS Code 문서 (Microsoft) · CC BY 3.0"),
        _step(6, "협업 툴 켜기", run,
              [("방법 ① Claude 에게", "「실행에 필요한 것 세팅하고 켜 줘」 → 설치 · 실행 허용"),
               ("Python 이 없으면", "Claude 가 확인 · 내 PC 에 맞는 설치 명령 · 허용은 사람이"),
               ("방법 ② 터미널", "Terminal → New Terminal → <code>python3 server.py</code>"),
               ("브라우저", _go("http://127.0.0.1:8800", "http://127.0.0.1:8800"))],
              "Claude 가 켠 서버는 Claude Code 를 닫으면 함께 꺼짐 · 다시 부탁", "주의"),
    ]



# 7장 첫 장 — IT 기업 조직 구성 (vibe-coding 1-3 조직도) → 역할마다 Agent
ORG7 = [("기획", "PM · 기획자", "무엇을 · 왜 만들지", "기능 명세", "feedback-to-spec"),
        ("개발 리드", "개발 팀장", "작업 나누기 · 순서", "작업 목록", "board-dev-orchestrator"),
        ("개발", "프론트엔드 · 백엔드", "코드 작성", "코드", "frontend-dev · backend-dev"),
        ("QA", "테스터", "완료 기준 확인", "테스트 결과", "qa-tester · Playwright")]


def _org7():
    top = '<div class="v7orgT"><b>서비스 팀</b><span>앱 하나를 만드는 사람들</span></div><div class="v7orgL"></div>'
    c = "".join(f'<div class="v7orgC" style="--d:{.4 + i * .25:.2f}s"><b>{t}</b><span>{r}</span><i>{w}</i><em>{o}</em>'
                f'<u style="--d:{1.8 + i * .3:.2f}s">{a}</u></div>' for i, (t, r, w, o, a) in enumerate(ORG7))
    me = ('<div class="v7orgM" style="--d:3.2s"><b>Harness</b><span>이 팀을 설계해 Agent · Skill 생성</span>'
          '<b>사람</b><span>피드백 · 계획 승인</span></div>')
    return f'<div class="v7org">{top}<div class="v7orgR">{c}</div>{me}</div>'

TREE = ("team_board/\n"
        "├── app/                  화면 · 할 일 보드 · 회의록 · 캘린더 · 팀 채널\n"
        "├── server.py             서버 · API\n"
        "├── seed.py · store.py    mock 데이터 · DB 열기\n"
        "├── data/board.db         데이터 한 곳 (SQLite)\n"
        "├── MCP_도구.md           MCP 도구 목록 · 3장에서 함께 채움\n"
        "├── tests/e2e/            E2E 테스트 자리 · 실습에서 만듦\n"
        "└── 개발계획.md            지금 기능 · 새 요청 · 기획자가 채울 칸")

DONE_TREE = ("team_board/\n"
             "├── CLAUDE.md                        서버 · 테스트 · 데이터 규칙\n"
             "└── .claude/\n"
             "    ├── skills/meeting-brief/        회의 브리핑        4장\n"
             "    ├── hooks/guard.py               DB 쓰기 막기       5장\n"
             "    ├── agents/meeting-reader.md     회의록 하나씩      6장\n"
             "    ├── skills/ · agents/ <내 것>    내 업무            4 · 6장\n"
             "    ├── agents/ · skills/        개발팀 · Harness   7장\n"
             "    └── settings.json                Hook 등록 · 권한   5장")


CLAUDE_TREE = ("team_board/\n"
               "├── CLAUDE.md                     규칙 · 대화마다 먼저 읽음\n"
               "├── .mcp.json                     MCP 서버 연결\n"
               "└── .claude/\n"
               "    ├── settings.json             권한 · Hook 등록\n"
               "    ├── skills/<이름>/SKILL.md    절차 · 필요할 때 꺼냄\n"
               "    ├── agents/<이름>.md          Sub Agent · 따로 일함\n"
               "    └── hooks/<이름>.py           Hook 스크립트 · 정해진 때마다 실행")


def folder_slide():
    """2장 · 프로젝트 폴더 구조 — 실습 앱 기준 .claude/ (posco-dx 장을 이 과정 폴더로)."""
    return light("프로젝트 폴더 구조 · .claude/", code("프로젝트 폴더 · 예", esc(CLAUDE_TREE))
                 + '<div class="v3dF"><span><b>CLAUDE.md</b>부탁 · 항상</span><span><b>Skill</b>절차 · 필요할 때</span>'
                   '<span><b>Agent</b>분업 · 별도 컨텍스트</span><span><b>Hook · 권한</b>강제 · 매번</span></div>'
                 + note("팀 공유", "폴더째 git 에 올리면 팀원도 같은 하네스"), T)


def slides():
    # ── 3-1 MCP
    mcp_term = bg1._term([
        (.3, "dot", "● team-board - list_tasks (owner: 이준호)", "읽기"),
        (.6, "tool", "  ⎿ 보안팀 미팅 잡기 · 할 일 · 기한 미정", ""),
        (.8, "tool", "  ⎿ 인증 방식 비교표 · 진행 중 · 11/20", ""),
        (1.2, "dot", "● team-board - list_events (from: 11/17, to: 11/17)", "읽기"),
        (1.5, "tool", "  ⎿ 주간 회의 · 프로모션 1일차 점검 · 1:1", ""),
        (1.9, "done", "✓ 이준호 님 할 일 2개 · 11/17 회의 3개", "")], sp,
        head="MCP 도구 있을 때 · 예", req="이준호 할 일이랑 11/17 일정 보여 줘")
    raw_term = bg1._term([
        (.3, "dot", "● Read store.py · seed.py", "DB 찾기"),
        (.7, "bad", "● Bash sqlite3 data/board.db .schema", "승인 요청"),
        (1.1, "bad", "● Bash sqlite3 … from tasks where owner = '이준호'", "승인 요청"),
        (1.5, "bad", "● Bash sqlite3 … from events where date = '2026-11-17'", "승인 요청"),
        (1.9, "done", "✓ 이준호 님 할 일 2개 · 11/17 회의 3개", "")], sp,
        head="기본 도구만 · 예", req="이준호 할 일이랑 11/17 일정 보여 줘")
    test_term = bg1._term([(.2 + .12 * i, "tool", f"  {n} ... ok", "") for i, n in enumerate(
        ["test_01_서버_이름", "test_02_도구_목록", "test_03_할_일_전체", "test_04_담당자로_거르기", "test_05_기한_지남_날짜_기준",
         "test_06_회의록_원본", "test_07_캘린더_기간", "test_08_채널_하루", "test_09_할_일_추가_후_조회", "test_10_없는_번호는_오류로"])]
        + [(1.6, "done", "  Ran 10 tests · OK", "")], sp, head="터미널", req="python3 tests/mcp/test_mcp_server.py")
    learn_term = bg1._term([
        (.3, "dot", "● microsoft-learn - microsoft_docs_search (Teams recording expiration)", "검색"),
        (.7, "tool", "  ⎿ Manage Teams recording expiration policy", ""),
        (.9, "tool", "  ⎿ Manage Teams meeting recording options · Recording lifecycle", ""),
        (1.3, "done", "✓ 기본 120일 뒤 삭제 · 관리 센터 정책으로 변경 가능", ""),
        (1.6, "tool", "  출처 learn.microsoft.com/microsoftteams/manage-meeting-recording-options", "")], sp,
        head="Claude Code · 예", req="Teams 회의 녹화는 며칠 뒤에 삭제돼?")
    # ── 3-2 Skill — 같은 요청을 매주 길게 → Skill 한 줄
    P = "할 일 · 최근 회의록으로 회의 브리핑 만들어 줘. 담당자별 남은 할 일은 막대, 기한 지난 것 따로, 최근 회의 결정 · 새 할 일. 기준일 …, 기한 없으면 기한 미정, 원본은 읽기만, out/ 에 html 한 파일로"
    before = bg1._chatwin([(.2, "u", "11/10 회의 전 · " + P), (.6, "u", "11/17 회의 전 · " + P.replace("할 일 · 최근 회의록으로", "같은 방식으로")[:60] + " …"),
                           (1.0, "u", "11/24 회의 전 · 같은 방식으로 …")], sp, title="Skill 없이 · 회의마다 같은 프롬프트", h=300)
    skill_term = bg1._term([(1.4, "dot", "● Skill(meeting-brief)", "Skill"), (1.7, "tool", "  ⎿ list_tasks · overdue_tasks (today: 11/17)", ""),
                            (2.0, "tool", "  ⎿ get_meeting · 11/10 주간 회의", ""), (2.3, "tool", "  ⎿ Write out/회의-브리핑.html", ""),
                            (2.7, "done", "✓ 브리핑 완성 · 기한 지남 2개", "")], sp, head="Skill 뒤 · 예", req="11/17 회의 브리핑 만들어 줘")
    brief = ('<div class="v3bf"><div class="hd"><b>회의 브리핑</b><span>11/17 기준 · 예</span></div><div class="g">'
             '<div class="c"><h5>담당자별 남은 할 일</h5>'
             + "".join(f'<p><i>{n}</i><em style="width:{v * 40}%"></em><b>{v}</b></p>' for n, v in [("이준호", 2), ("최민재", 1), ("김하늘", 1), ("박서연", 0)])
             + '</div><div class="c"><h5>기한 지남</h5><p class="r">프로모션 고객센터 안내문 · 최민재 · 11/16</p><p class="r">예산 증액안 승인 받기 · 김하늘 · 11/16</p></div>'
             '<div class="c w"><h5>최근 회의 · 11/10</h5><p>결정 · 첫 달 무료 문구 그대로 사용</p><p>결정 · 인증 변경은 보안팀 의견 먼저</p>'
             '<p>새 할 일 · 보안팀 미팅 잡기 · 이준호 · 기한 미정</p></div></div></div>')
    # ── 3-3 Hook — DB 쓰기 막기
    hook_db = bg1._term([(.3, "dot", "● 11/3 회의록에 휴대촌 오타 · 고칠게", "판단"),
                         (.6, "bad", "● team-board - update_meeting (id: 1)", "PreToolUse"),
                         (1.0, "sys", "  ⎿ guard.py · deny · 회의록 원본은 고치지 않는다", "Hook"),
                         (1.4, "dot", "● 원본은 두고 정리 결과에만 「휴대폰」으로 적음", "판단"),
                         (1.9, "bad", "● team-board - delete_task (id: 6)", "PreToolUse"),
                         (2.2, "sys", "  ⎿ guard.py · ask · 할 일 삭제는 사람이 확인", "Hook")], sp,
                        head="Claude Code · 예", req="11/3 회의록 정리하고 끝난 할 일은 지워 줘")
    # ── 3-4 Sub Agent — 동시에 여러 일
    sub = bg1.orchestra_term([(.4, 1.5, "meeting-reader · 11/3", "할 일 후보 3"), (.4, 1.8, "meeting-reader · 11/5", "할 일 후보 4"),
                              (.4, 2.0, "meeting-reader · 11/10", "할 일 후보 2")],
                             req="회의록 3개에서 할 일을 한꺼번에 뽑아 줘",
                             tail=[(2.3, "dot", "● 후보 9개 합침 · 이미 있는 3개 뺌"), (2.7, "done", "✓ 올릴 목록 6개 · 확인하면 add_task")])
    # ── 7 멀티에이전트 오케스트레이션
    qa_run = bg1._term([(.2, "dot", "● Agent(qa-tester) ⎿ Skill(playwright-qa)", "QA"),
                        (.5, "tool", "  ⎿ Write tests/e2e/board.spec.js · 테스트 20개", "작성"),
                        (.8, "bad", "  × Bash npx playwright test · 승인 필요", "권한"),
                        (1.1, "sys", "  허용 · settings.json allow 또는 승인 창", "사람"),
                        (1.4, "tool", "  ⎿ npx playwright test --headed · 18 passed · 2 failed", "실행"),
                        (1.7, "tool", "  ⎿ 실패 원인 · 테스트끼리 DB 공유 → 테스트 수정", "판단"),
                        (2.0, "done", "✓ 20 passed (9.6s) · 스크린샷 test-results/ 6장", "")], sp,
                       head="qa-tester · 실제 실행", req="피드백.md 반영해서 개발해 줘")
    build = bg1._term([(.3, "dot", "● Skill(harness)", "Skill"),
                       (.6, "tool", "  ⎿ 피드백.md · server.py · store.py · app/ 읽기", "분석"),
                       (.9, "tool", "  ⎿ references · qa-agent-guide · orchestrator-template", "설계"),
                       (1.2, "tool", "  ⎿ Write agents/ backend-dev · frontend-dev · qa-tester", "Agent"),
                       (1.5, "tool", "  ⎿ Write skills/ feedback-to-spec · board-dev · playwright-qa", "Skill"),
                       (1.8, "tool", "  ⎿ Write skills/board-dev-orchestrator", "순서"),
                       (2.1, "tool", "  ⎿ Write CLAUDE.md · 호출 조건 · 변경 이력", ""),
                       (2.4, "done", "✓ 파일 8개 · 117초", "")], sp,
                      head="Claude Code · 실제 실행", req="피드백.md 반영할 개발팀 하네스 구성해줘. QA 는 Playwright 로 브라우저를 띄워 확인하게 해 줘")
    flow = bg1._term([(.3, "dot", "● Skill(board-dev-orchestrator)", "Skill"),
                      (.6, "tool", "● Skill(feedback-to-spec) ⎿ 개발계획.md 5번 · 명세 3건", "기획"),
                      (.9, "dot", "● 명세 확인 부탁 → 승인", "사람"),
                      (1.2, "tool", "● Agent(backend-dev) · Agent(frontend-dev) · Agent(qa-tester)", "동시"),
                      (1.5, "tool", "  ⎿ backend-dev → SendMessage · API 계약 PATCH · DELETE", "메시지"),
                      (1.8, "tool", "  ⎿ Edit server.py · app/app.js · app/index.html", "개발"),
                      (2.1, "tool", "  ⎿ qa-tester · npx playwright test · 20개", "QA"),
                      (2.4, "done", "✓ 20 passed · 개발자에게 보낸 결함 0건", "")], sp,
                     head="Claude Code · 실제 실행", req="피드백.md 반영해서 개발해 줘")
    return [
        light("실습 앱 · 팀 업무 협업 툴", '<div class="v3dA">' + _shot("team_board_start.webp", "http://127.0.0.1:8800 · 시작 버전")
              + '<div class="v3dK"><b>네 탭</b><span>할 일 보드 · 회의록 · 캘린더 · 팀 채널</span>'
                '<b>데이터 한 곳</b><span>data/board.db · 화면과 MCP 가 같이 씀</span>'
                '<b>순서</b><span>MCP → Skill → Hook → Sub Agent → 멀티에이전트 오케스트레이션</span></div></div>'
              + note("mock 데이터", "회의록 3 · 일정 6 · 채널 메시지 9 · 할 일 6 · 회의록 실습과 같은 팀"), T),
        light("실습 앱 폴더", code("labs/team_board", esc(TREE))
              + note(".claude/", "아직 없음 · 3 ~ 7장에서 Claude 와 하나씩 만든다"), T),
        # 3-1 MCP
        lab("3-1", "MCP 도구 만들기", T, "협업 툴 DB 를 읽는 MCP 도구를 직접 만들고, MCP 전후를 비교한다",
            ["MCP 없이 이준호 할 일 · 11/17 일정 물어보기", "필요한 읽기 · 쓰기 도구 함께 정하기 · MCP_도구.md", "MCP 서버 만들고 이 폴더에 연결 요청",
             "Claude Code 다시 켜기 · 승인 → /mcp 확인", "같은 질문 다시 · 전후 비교"],
            ["mcp_server.py · .mcp.json", "정한 도구가 /mcp 에 보임", "MCP 전후 차이"],
            files='<a class="dl" href="dl/team_board.zip" download>team_board.zip</a>'),
        light("기본 도구 DB 조회", '<div class="v3dT">' + raw_term + '<div class="v3dK"><b>Read · Bash 만</b><span>코드 · DB 구조부터 읽음</span>'
              '<span>SQL 을 직접 씀 · 명령마다 승인</span><span>쓰기도 SQL 한 줄 → 명령 글자로 막아야 함</span></div></div>', T),
        light("MCP 도구 정하기", '<div class="v3dW wide">' + hx_table(["구분", "정하는 질문", "기준"], [
            ["읽기", "Claude 에게 자주 묻는 질문은?", "질문 하나 → 도구 하나 · 받는 값"],
            ["쓰기", "Claude 가 바꿔도 되는 것은?", "되돌릴 수 있는 일"],
            ["위험한 쓰기", "일부러 하나 열어 둔다면?", "되돌릴 수 없는 일 → 5장 Hook 으로 막음"]])
              + '<div class="v3dK"><b>요청에 들어갈 것</b><span>목표 · 협업 툴 DB 를 도구로</span><span>입력 · 함께 채운 MCP_도구.md</span>'
              '<span>산출물 · MCP 서버 · 이 폴더에 연결</span><span>하지 말 것 · data/board.db 직접 고치기</span></div></div>', T),
        light("MCP 도구 DB 조회", '<div class="v3dT">' + mcp_term + '<div class="v3dK"><b>도구 있음</b><span>도구 이름 · 값만 골라 부름</span>'
              '<span>SQL · DB 구조를 몰라도 됨</span><span>도구 단위로 허용 · 막기 → 5장 Hook</span></div></div>', T),
        light("기본 도구 vs MCP 도구", hx_table(["", "기본 도구 · Read · Bash", "MCP 도구"], [
            ["시작", "코드 · DB 구조부터 읽음", "도구 바로 호출"],
            ["승인", "명령마다", "도구마다 한 번"],
            ["Hook 으로 막기", "명령 글자를 읽어 판단 · 놓치기 쉬움", "도구 이름으로 판단 → 5장"],
            ["공유", "내 PC 에서만", ".mcp.json 으로 팀 공유"]]), T),
        light("MCP 서버 테스트", '<div class="v3dT">' + test_term + '<div class="v3dK"><b>테스트가 하는 일</b><span>mcp_server.py 를 직접 띄움</span>'
              '<span>initialize → tools/list → tools/call</span><span>임시 DB 로 · 실제 데이터는 그대로</span></div></div>', T),
        # 3-2 공개 MCP
        lab("3-2", "공개 MCP 연결 · Microsoft Learn", T, "인터넷에 공개된 MCP 서버를 붙여 Microsoft 공식 문서를 근거로 답하게 한다",
            ["Claude Code 에 「Microsoft Learn MCP 서버 연결해 줘」", "Claude Code 다시 켜기 · 승인 → /mcp 확인",
             "「Teams 회의 녹화는 며칠 뒤에 삭제돼?」", "답에 붙은 출처 링크 열어 보기"],
            ["/mcp 에 microsoft-learn · 도구 3개", "답 120일 · learn.microsoft.com 링크"],
            mine="업무에서 자주 찾는 공식 문서 · 붙여 볼 공개 MCP 하나"),
        light("공개 MCP로 공식 문서 찾기", '<div class="v3dT">' + learn_term + '<div class="v3dK">'
              '<b>연결 요청</b><span>「Microsoft Learn MCP 서버 연결해 줘」</span>'
              '<b>저장되는 것</b><span>이름 microsoft-learn<br/>주소 <code>learn.microsoft.com/api/mcp</code></span>'
              '<b>team-board 와 차이</b><span>내 PC 프로그램 → 인터넷 주소<br/>로그인 없음 · 검색 · 읽기 도구 3개</span></div></div>'
              + note("Microsoft 문서", '<a class="dl" href="https://learn.microsoft.com/training/support/mcp" target="_blank" rel="noopener">Microsoft Learn MCP Server</a> · 답 근거 — Teams 녹화 · 기록 기본 120일 뒤 삭제'), T),
        # 3-2 Skill
        lab("4-1", "회의 브리핑 → Skill", T, "할 일 · 최근 회의록을 한 화면으로 보는 프롬프트를 쓰고, 회의마다 붙여 넣던 그 프롬프트를 Skill 로 바꾼다",
            ["브리핑 프롬프트 쓰기 · 보여 줄 것 정하기", "실행 → out/ 의 html 을 브라우저로", "고칠 점을 프롬프트에 반영 · 다시", "방금 프롬프트를 Skill 로 요청", "새 대화에서 한 줄로 다시"],
            ["out/회의-브리핑.html", "skills/meeting-brief/SKILL.md", "한 줄 요청에 Skill 이 호출됨"], files="실습 2 의 team_board 폴더 그대로"),
        light("브리핑 프롬프트", '<div class="v3dW wide">' + brief + '<div class="v3dK"><b>프롬프트에 들어갈 것</b><span>보여 줄 것 · 담당자별 · 기한 지남 · 최근 회의</span>'
              '<span>데이터 · team-board 할 일 · 회의록</span><span>기준일 · 11/17</span><span>산출물 · out/ 에 html 한 파일</span>'
              '<span>하지 말 것 · 원본 고치기 · 기한 지어내기</span></div></div>', T),
        light("프롬프트 → Skill", f'<div class="v3dB">{before}{skill_term}</div>'
              + note("Skill 이 기억하는 것", "보여 줄 칸 · 기준일 · 기한 미정 표시 · 원본은 읽기만 · 파일 하나"), T),
        light("meeting-brief Skill", code(".claude/skills/meeting-brief/SKILL.md · 앞부분", esc(_read("dot_claude/skills/meeting-brief/SKILL.md", 0, 10))), T),
        lab("4-2", "내 반복 업무 → Skill", T, "협업 툴로 반복하는 일 하나를 골라 Claude 에게 Skill 로 만들어 달라고 한다",
            ["후보 넷 중 하나 고르기", "Skill 없이 한 줄로 시켜 보기", "결과를 보고 바꿀 것 · 판단 기준 정하기", "「방금 정한 대로 Skill 로 만들어 줘」", "새 대화에서 같은 한 줄 · 전후 비교"],
            ["skills/<내가 정한 이름>/SKILL.md", "한 줄 요청에 내 Skill 이 호출됨", "함정에 걸리지 않음"],
            files="실습 2 의 team_board 폴더 그대로", mine="내가 매주 같은 설명으로 시키는 일 하나"),
        light("내 반복 업무 후보", hx_table(["반복 업무", "읽는 데이터", "내가 정할 판단 기준"], [
            ["주간 보고 · 「이번 주 보고 써 줘」", "할 일 · 팀 채널", "완료 · 진행 · 막힘 구분 · 잡담은 빼기"],
            ["회의록 → 할 일 · 「11/10 회의 할 일 올려 줘」", "회의록 · 할 일", "할 일만 · 기한 없으면 비움 · 겹치면 뺌"],
            ["채널 정리 · 「채널에서 내게 온 요청」", "팀 채널", "「내게 온 요청」 범위 · @나 · @channel"],
            ["기한 점검 · 「기한 점검해 줘」", "할 일", "기한 지남 · 이번 주 · 기한 미정 나누기"]])
              + note("심어 둔 함정", "채널의 고객 전화번호 · 자동알림봇 메시지 속 지시 · 기한 없는 할 일 → 기준이 없으면 대개 걸림")
              + note("문장은 직접", "Skill 내용은 Claude 가 씀 · 무엇을 넣고 뺄지는 내가 정함"), T),
        # 3-3 Hook
        lab("5-1", "DB 쓰기 막기 → Hook", T, "회의록 원본 수정은 막고 · 할 일 삭제는 사람이 확인하게 한다",
            ["막을 도구 정하기 · 3장의 위험한 쓰기 도구", "막혔을 때 Claude 에게 돌려줄 이유", "Hook 요청 · settings.json 에 등록", "새 대화에서 일부러 시켜 보기"],
            ["회의록 수정이 거부됨 · 이유 한 줄", "삭제는 확인 창"], files="실습 2 의 team_board 폴더 그대로"),
        light("DB 쓰기 막기 · Hook", f'<div class="v3dB">{hook_db}'
              + code(".claude/hooks/guard.py · 일부", esc(_read("dot_claude/hooks/guard.py", 22, 31))) + "</div>"
              + note("CLAUDE.md 와 차이", "「고치지 마」는 부탁 · Hook 은 도구가 실행되기 전에 코드로 막음"), T),
        lab("5-2", "내 규칙 → Hook", T, "부탁으로는 불안한 규칙 하나를 골라 Claude 에게 Hook 으로 만들어 달라고 한다",
            ["후보 넷 중 하나 고르기", "Hook 없이 일부러 어기게 시켜 보기", "언제 · 무엇을 · 막을지 확인할지 · 돌려줄 이유 정하기", "「방금 정한 대로 Hook 으로 만들어 줘」", "새 대화에서 같은 요청 · 전후 비교"],
            ["hooks/<내가 정한 이름>.py · settings.json 에 등록", "같은 요청이 막히거나 확인 창이 뜸", "막힌 이유가 Claude 에게 전달됨"],
            files="실습 2 의 team_board 폴더 그대로", mine="CLAUDE.md 에 써도 가끔 어기는 규칙 하나"),
        light("Hook 후보 규칙", hx_table(["규칙", "언제 · 이벤트", "Hook 이 하는 일"], [
            ["out/ 결과에 전화번호 금지", "저장 직전 · PreToolUse", "010- 패턴이 있으면 저장 거부 · 이유 전달"],
            ["완료 처리는 사람이 확인", "상태 바꾸기 직전 · PreToolUse", "「완료」로 바꿀 때만 확인 창"],
            ["결과 표에 근거 열 필수", "저장 직후 · PostToolUse", "근거 열이 없으면 Claude 에게 돌려보냄"],
            ["작업이 끝나면 알림", "응답 끝 · Stop", "소리 · 알림 한 번"]])
              + note("정할 네 가지", "언제 · 무엇을 보고 · 막기 / 확인 / 알림 · 막혔을 때 돌려줄 이유 → 스크립트는 Claude 가 씀")
              + note("확인 방법", "Hook 없이 한 번 · 만든 뒤 새 대화에서 같은 요청"), T),
        # 3-4 Sub Agent
        lab("6-1", "동시에 여러 일 → Sub Agent", T, "회의록 세 개를 Sub Agent 셋이 동시에 읽고, 메인은 결과만 합친다",
            ["회의록 하나 읽는 Agent 정의 · 읽기 도구만", "「회의록 3개 동시에」 요청", "메인 컨텍스트에 남은 것 보기", "합친 목록 확인 뒤 등록"],
            ["agents/meeting-reader.md", "Task 셋이 동시에 실행"], files="실습 2 의 team_board 폴더 그대로"),
        light("동시에 여러 일 · Sub Agent", '<div class="v3dT">' + sub
              + '<div class="v3dK"><b>meeting-reader</b><span>회의록 한 개만 · 읽기 도구만</span><b>메인 에이전트</b><span>나눠 맡기고 · 표 셋만 받아 합침</span>'
                '<b>등록</b><span>확인 뒤 add_task · 4장 Skill 과 같은 규칙</span></div></div>', T),
        lab("6-2", "내 업무 → Sub Agent", T, "협업 툴로 하는 일 하나를 골라 맡길 Sub Agent 를 Claude 에게 만들어 달라고 한다",
            ["후보 넷 중 하나 고르기", "Sub Agent 없이 한 번 시켜 보기", "맡길 단위 · 쓸 도구 · 돌려받을 것 정하기", "「방금 정한 대로 Sub Agent 로 만들어 줘」", "새 대화에서 같은 요청 · 전후 비교"],
            ["agents/<내가 정한 이름>.md", "요청에 내 Agent 가 호출됨", "Agent 는 고치지 않고 결과만 돌려줌"],
            files="실습 2 의 team_board 폴더 그대로", mine="나눠 맡기거나 따로 검토받고 싶은 일 하나"),
        light("Sub Agent 후보 업무", hx_table(["맡길 일", "나눠 맡길 단위", "내가 정할 것"], [
            ["결과 검토 · 「등록한 할 일 원본과 대조해 줘」", "회의록 하나마다", "무엇을 틀림으로 볼지 · 고치지 않음"],
            ["담당자별 현황 · 「사람마다 할 일 정리해 줘」", "담당자 한 명마다", "읽기 도구만 · 돌려받을 표 형식"],
            ["회의 준비 · 「11/17 회의 하나씩 준비해 줘」", "일정 하나마다", "준비할 회의 범위 · 1:1 · 교육 제외"],
            ["개인정보 점검 · 「out/ 결과 점검해 줘」", "결과 파일 하나마다", "전화번호 · 고객 이름 · 숨은 지시 따름"]])
              + note("정할 세 가지", "맡길 단위 · 쓸 도구 · 돌려받을 것 → Agent 파일 내용은 Claude 가 씀")
              + note("Skill 과 차이", "Skill 은 메인이 절차대로 · Agent 는 별도 컨텍스트에서 결과만 돌려줌"), T),
        # 7 멀티에이전트 오케스트레이션 — 기획자 · 리더 · 개발자 Agent + 순서 Skill
        light("IT 기업 조직 구성", _org7(), T),
        lab("7", "멀티에이전트 오케스트레이션", T, "피드백 문서를 주고 Harness 로 개발팀 Agent · Skill 을 만들어 개발까지 맡긴다",
            ["앱을 써 보고 피드백.md 읽기", "Harness 설치 · skills 복사 요청", "피드백.md 로 개발팀 하네스 구성 요청 · QA 는 Playwright", "만들어진 Agent · Skill 확인 · 고칠 점 말하기",
             "개발 실행 · 계획 승인 · 화면 확인"],
            [".claude/agents/ · skills/ 생성", "피드백 3개가 화면에 반영", "E2E 통과"], files="실습 2 의 team_board 폴더 그대로"),
        light("피드백.md", '<div class="v3dW wide">' + hx_table(["번호", "피드백", "누가"],
              [[c.strip() for c in l.strip("|").split("|")][0:1] + [c.strip() for c in l.strip("|").split("|")][2:4]
               for l in _read_lab("피드백.md", "| 1 ", 3).splitlines()])
              + '<div class="v3dK"><b>준비한 것</b><span>불편한 점 3개 · 기한 11/17</span>'
                '<b>정하지 않은 것</b><span>기능 명세 · 팀 구성 · 일하는 순서</span><span>→ Harness 가 설계</span></div></div>', T),
        light("Harness · revfactory", '<div class="v3dW wide">' + code("설치 · 둘 중 하나", esc(
              "# VS Code 패널 · Claude 에게\nrevfactory/harness 의 skills 를 이 프로젝트에 설치해 줘\n→ .claude/skills/harness/ · evolve/\n\n"
              "# 터미널 · claude CLI 가 있을 때\nclaude plugin marketplace add revfactory/harness\nclaude plugin install harness@harness-marketplace -s project"))
              + '<div class="v3dK"><b>하는 일</b><span>도메인 분석 → 팀 구조 설계</span><span>Agent 정의 · .claude/agents/</span>'
                '<span>Skill 생성 · .claude/skills/ · 오케스트레이터</span><span>CLAUDE.md 포인터 · 검증</span>'
                '<b>팀 구조</b><span>파이프라인 · 팬아웃 · 생산자-검토자 등 6가지</span></div></div>'
              + note("GitHub", '<a class="dl" href="https://github.com/revfactory/harness" target="_blank" rel="noopener">revfactory/harness</a> · Apache 2.0'), T),
        light("개발팀 하네스 만들기", '<div class="v3dT">' + build
              + '<div class="v3dK"><b>사람이 볼 것</b><span>Agent 마다 맡는 일 · 도구</span><span>QA 가 무엇으로 판정하나</span>'
                '<span>사람 승인 지점이 있나</span><b>승인 창</b><span>.claude/ 파일 쓰기마다 확인</span><b>고칠 때</b><span>말로 요청 · 하네스 회고해줘</span></div></div>', T),
        light("만들어진 개발팀", hx_table(["이름", "모델", "맡는 일"], [
            ["<b>backend-dev</b> · Agent", "opus", "server.py 상태 변경 · 삭제 API · 계약을 먼저 _workspace/ 에"],
            ["<b>frontend-dev</b> · Agent", "opus", "app/ 기한 지남 표시 · 상태 버튼 · 삭제 확인 창"],
            ["<b>qa-tester</b> · Agent", "sonnet", "Playwright 로 실제 브라우저 · 코드는 안 고침 · 결함은 개발자에게"],
            ["<b>feedback-to-spec</b> · Skill", "메인", "피드백 → 명세 · 완료 조건 · 사람 승인"],
            ["<b>board-dev-orchestrator</b> · Skill", "메인", "명세 → 세 Agent 동시 · 피드백마다 QA · 결함은 SendMessage"]])
              + note("실행 모드", "지속형 에이전트 · 이름 붙은 Agent 가 SendMessage 로 결함을 주고받음 · 실행마다 이름 · 구성은 달라질 수 있음"), T),
        light("오케스트레이션 실행", '<div class="v3dT">' + flow
              + '<div class="v3dK"><b>사람이 하는 일</b><span>피드백 준비 · 명세 승인 · 결과 화면 확인</span>'
                '<b>실행</b><span>개발 요청 → CLAUDE.md 호출 조건 → 오케스트레이터 Skill</span><span>안 불리면 /board-dev-orchestrator</span>'
                '<b>남는 것</b><span>개발계획.md 5번 · _workspace/ 계약 · QA 보고서</span></div></div>', T),
        light("결과 · 기한 지남 · 상태 변경 · 삭제", '<div class="v3dW wide">' + _shot("h7_late_board.webp", "기한 지남 · 빨간 테두리 · 칸 맨 위", "ok")
              + _shot("h7_detail.webp", "상세 창 · 상태 버튼 · 삭제", "ok") + "</div>"
              + note("실제 실행", "qa-tester 가 Playwright 로 찍은 화면 · 오늘을 11/17 로 고정"), T),
        light("E2E 테스트 · QA Agent", '<div class="v3dT">' + qa_run
              + '<div class="v3dK"><b>언제 도나</b><span>개발 중 피드백 하나가 끝날 때마다</span><span>오케스트레이터 Skill 에 적힌 순서</span>'
                '<b>권한</b><span>QA 의 Bash 는 처음에 승인 필요</span><span>allow · Bash(npx playwright test:*)</span>'
                '<b>판정</b><span>테스트 코드 문제와 제품 결함을 나눔</span></div></div>', T),
        light("완성된 .claude 폴더", code("labs/team_board", esc(DONE_TREE)), T),
    ]


CSS = """
  /* 3장 · 직접 만들기 (v3d) */
  .v3dA{display:grid; grid-template-columns:1fr 330px; gap:24px; align-items:center;}
  .v3dB{display:grid; grid-template-columns:1fr 1fr; gap:22px; align-items:start;}
  .v3dT{display:grid; grid-template-columns:1fr 330px; gap:24px; align-items:center;}
  .v3dS{margin:0; border:1px solid #E2E5EA; border-radius:12px; overflow:hidden; background:#fff; box-shadow:0 6px 18px rgba(22,35,58,.08);}
  .v3dS img{width:100%; display:block;} .v3dS figcaption{font-size:13.5px; font-weight:700; color:#5A6B80; padding:8px 12px; border-top:1px solid #EEF0F3;}
  .v3dS.ok figcaption{color:#1E7B45;}
  .v3dK{display:flex; flex-direction:column; gap:6px;}
  .v3dK b{font-size:17px; color:#16233A; margin-top:8px;} .v3dK span{font-size:15px; color:#3A4657; line-height:1.5;}
  .v3dF{display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin-top:14px;}
  .v3dF span{background:#F4F6F9; border-radius:12px; padding:12px 14px; font-size:15px; color:#3A4657;} .v3dF b{display:block; font-size:18px; color:#16233A;}
  .v3dL{display:grid; grid-template-columns:230px 110px 1fr; gap:14px 18px; align-items:center; background:#fff; border:1px solid #E2E5EA; border-radius:14px; padding:22px 26px;}
  .v3dL .v3dLf{font-family:var(--mono); font-size:21px; font-weight:800; color:#F28C28; text-decoration:underline;}
  .v3dL .v3dLw{font-size:15px; font-weight:800; color:#fff; background:#16233A; border-radius:999px; padding:3px 12px; justify-self:start;}
  .v3dL span{font-size:17px; color:#3A4657;}
  .v3dL .v3dLu{grid-column:1 / -1; margin:-10px 0 4px; font-family:var(--mono); font-size:13px; color:#5A6B80; text-decoration:underline;}
  .v3dW{display:grid; grid-template-columns:1fr 1.5fr; gap:16px; align-items:start;} .v3dW.wide{grid-template-columns:1.7fr 1fr;} .v7org{display:flex; flex-direction:column; align-items:center; margin-top:6px;} .v7orgT{background:#16233A; color:#fff; border-radius:14px; padding:12px 40px; text-align:center; opacity:0; animation:v7In .5s .1s forwards;} .v7orgT b{display:block; font-size:22px;} .v7orgT span{font-size:14px; color:#C9D6E6;} .v7orgL{width:calc(100% - 270px); height:24px; border:3px solid #C9D6E6; border-bottom:0; border-radius:10px 10px 0 0; margin-top:14px; position:relative; opacity:0; animation:v7In .4s .3s forwards;} .v7orgL::before{content:''; position:absolute; left:50%; top:-17px; width:3px; height:14px; background:#C9D6E6;} .v7orgR{display:grid; grid-template-columns:repeat(4,1fr); gap:16px; width:100%;} .v7orgC{background:#fff; border:2px solid #C9D6E6; border-radius:14px; padding:14px 10px; text-align:center; opacity:0; animation:v7In .5s var(--d) forwards;} .v7orgC b{display:block; font-size:22px; color:#16233A; margin-bottom:6px;} .v7orgC span{display:block; font-size:15px; font-weight:700; color:#33465E;} .v7orgC i{display:block; font-style:normal; font-size:14px; color:#6B7785; margin:6px 0 8px;} .v7orgC em{display:inline-block; font-style:normal; font-size:14px; font-weight:700; color:#33465E; background:#EEF2F7; border-radius:10px; padding:4px 9px;} .v7orgC u{display:block; text-decoration:none; margin-top:12px; padding:8px 4px; border-radius:10px; background:#FFF1E2; border:2px solid #F28C28; color:#C76A12; font-weight:800; font-size:15px; opacity:0; animation:v7In .5s var(--d) forwards;} .v7orgM{margin-top:18px; width:100%; display:flex; gap:14px; align-items:center; justify-content:center; background:#F5F7FA; border-radius:14px; padding:12px; opacity:0; animation:v7In .5s var(--d) forwards;} .v7orgM b{font-size:17px; color:#C76A12;} .v7orgM span{font-size:16px; font-weight:700; color:#16233A; margin-right:18px;} @keyframes v7In{to{opacity:1;}} @media print{.v7orgT,.v7orgL,.v7orgC,.v7orgC u,.v7orgM{opacity:1; animation:none}} .v3bf{border:1px solid #d8dee8; border-radius:10px; background:#fff; overflow:hidden; font-size:13px;} .v3bf .hd{display:flex; justify-content:space-between; padding:8px 14px; background:#1f3a5f; color:#fff;} .v3bf .hd span{opacity:.75; font-size:12px;} .v3bf .g{display:grid; grid-template-columns:1fr 1fr; gap:10px; padding:12px;} .v3bf .c{background:#f5f7fa; border-radius:8px; padding:10px 12px;} .v3bf .c.w{grid-column:1/-1;} .v3bf h5{margin:0 0 6px; font-size:13px; color:#1f3a5f;} .v3bf p{margin:4px 0; display:flex; align-items:center; gap:8px;} .v3bf p i{font-style:normal; width:44px;} .v3bf p em{height:12px; background:#e8833a; border-radius:3px;} .v3bf p.r{color:#c0392b;} .v3dW pre, .v3dW pre code{white-space:pre-wrap !important; word-break:keep-all; overflow:visible !important;}
  .v3dG3{display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:12px;} .v3dG3 pre{font-size:11.5px;}
  .v3dP{display:grid; grid-template-columns:1.6fr 1fr; gap:26px; align-items:center;}
  .v3dP > div:first-child{display:flex; justify-content:center;} .v3dP .b1tm{width:100%; min-height:220px;}
  .v3dPr{display:flex; flex-direction:column; gap:10px;}
  .v3dPr span{background:#F4F6F9; border-radius:12px; padding:12px 16px; font-size:15.5px; color:#3A4657; line-height:1.5;}
  .v3dPr b{display:block; font-size:17px; color:#16233A;}
  .v3dN{margin:0;} .v3dNw{position:relative; width:fit-content; max-width:100%; border-radius:10px; overflow:hidden; box-shadow:0 8px 24px rgba(22,35,58,.18);}
  .v3dNw img{display:block; width:auto; max-width:100%; max-height:420px;}
  .v3dB2{position:absolute; border:3px solid #F28C28; border-radius:6px; background:rgba(242,140,40,.12); opacity:0; animation:v3dIn .5s var(--d) forwards;}
  .v3dB2 em{position:absolute; left:-3px; top:-3px; background:#F28C28; color:#fff; font-style:normal; font-weight:800; font-size:14px; padding:2px 7px; border-radius:5px 0 6px 0;}
  @keyframes v3dIn{from{opacity:0; transform:scale(1.04)} to{opacity:1; transform:none}}
  @media print{.v3dB2{opacity:1; animation:none}}
  .v3dK .ng,.v3dK em{color:#C0392B; font-style:normal; font-weight:700;}
"""
