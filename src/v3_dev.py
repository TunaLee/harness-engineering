"""3장 직접 만들기 — 팀 업무 협업 툴(labs/team_board)에 빈 기능 개발 → E2E 테스트 → 테스트 Skill → 자동 E2E Hook → 검토 Agent.

화면은 실제 캡처(docs/img/team_board_start · done), 터미널 출력은 실제로 돌린 결과, 파일 내용은 labs/team_board/solution 에서 읽는다.
"""
from pathlib import Path

import bg1
from deck import lab, light
from hx import code, esc, note

T = "3장"
LAB = Path(__file__).resolve().parent.parent / "labs" / "team_board"
SOL = LAB / "solution"
sp = bg1._sp()


def _read(p, a=None, b=None):
    lines = (SOL / p).read_text(encoding="utf-8").splitlines()
    return "\n".join(lines[a:b])


def _shot(img, cap, cls=""):
    return f'<figure class="v3dS {cls}"><img src="img/{img}" alt="{cap}"/><figcaption>{cap}</figcaption></figure>'


TREE = ("team_board/\n"
        "├── app/                  화면 · 할 일 보드 · 회의록 · 캘린더 · 팀 채널\n"
        "├── server.py             서버 · API          ← F5 비어 있음\n"
        "├── seed.py · store.py    mock 데이터 · DB 열기\n"
        "├── data/board.db         데이터 한 곳 (SQLite)\n"
        "├── mcp_server.py         MCP 서버 team-board · 도구 11개\n"
        "├── .mcp.json             Claude Code 가 MCP 서버를 띄우는 설정\n"
        "├── tests/mcp/            MCP 서버 테스트 예제\n"
        "├── tests/e2e/            E2E 테스트 자리 · 실습에서 만듦\n"
        "└── 개발계획.md            F1 ~ F5 · 완료 기준")

DONE_TREE = ("team_board/\n"
             "├── CLAUDE.md                       서버 · 테스트 · 데이터 규칙\n"
             "└── .claude/\n"
             "    ├── skills/e2e-test/SKILL.md    테스트 절차        3장\n"
             "    ├── settings.json               Hook 등록 · 권한   3장\n"
             "    ├── hooks/run_e2e.py            고칠 때마다 E2E    3장\n"
             "    ├── hooks/guard.py              회의록 원본 보호   7장\n"
             "    ├── agents/code-reviewer.md     코드 검토          3장\n"
             "    └── agents/notes-checker.md     회의록 대조        8장")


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
                   '<span><b>Agent</b>분업 · 따로 컨텍스트</span><span><b>Hook · 권한</b>강제 · 매번</span></div>'
                 + note("팀 공유", "폴더째 git 에 올리면 팀원도 같은 하네스"), T)


def slides():
    mcp_term = bg1._term([
        (.3, "dot", "● team-board - list_tasks (owner: 이준호)", "읽기"),
        (.6, "tool", "  ⎿ 보안팀 미팅 잡기 · 할 일 · 기한 미정", ""),
        (.8, "tool", "  ⎿ 인증 방식 비교표 · 진행 중 · 11/20", ""),
        (1.2, "dot", "● team-board - list_events (from: 11/17, to: 11/17)", "읽기"),
        (1.5, "tool", "  ⎿ 주간 회의 · 프로모션 1일차 점검 · 1:1", ""),
        (1.9, "done", "✓ 이준호 님 할 일 2개 · 내일 회의 3개", "")], sp,
        head="Claude Code · team_board", req="이준호 할 일이랑 내일 일정 보여 줘")
    test_term = bg1._term([(.2 + .12 * i, "tool", f"  {n} ... ok", "") for i, n in enumerate(
        ["test_01_서버_이름", "test_02_도구_목록", "test_03_할_일_전체", "test_04_담당자로_거르기", "test_05_기한_지남_날짜_기준",
         "test_06_회의록_원본", "test_07_캘린더_기간", "test_08_채널_하루", "test_09_할_일_추가_후_조회", "test_10_없는_번호는_오류로"])]
        + [(1.6, "done", "  Ran 10 tests · OK", "")], sp, head="터미널", req="python3 tests/mcp/test_mcp_server.py")
    e2e_fail = bg1._term([(.2, "tool", "  ✓ F1 · 세 칸 보드와 개수", ""), (.35, "tool", "  ✓ F3 · 할 일 추가 후 새로고침", ""),
                          (.5, "bad", "  × F4 · 기한 지남 표시", "빈 기능"), (.65, "bad", "  × F5 · 다음 단계로 옮기기", "빈 기능"),
                          (.8, "bad", "  × F5 · 삭제", "빈 기능"), (1.0, "sys", "  3 failed · 5 passed", "")], sp,
                         head="시작 버전", req="npx playwright test")
    e2e_ok = bg1._term([(1.4 + .1 * i, "tool", f"  ✓ {n}", "") for i, n in enumerate(
        ["F1 · 세 칸 보드와 개수", "F3 · 할 일 추가 후 새로고침", "F3 · 빈 할 일은 저장 안 함", "F4 · 기한 지남 표시", "F4 · 기한 미정은 제외",
         "F5 · 다음 단계로 옮기기", "F5 · 삭제", "회의록 · 11/10 원본"])] + [(2.4, "done", "  8 passed (3.3s)", "")], sp,
        head="F4 · F5 만든 뒤", req="npx playwright test")
    hook_term = bg1._term([(.3, "tool", "● Edit app/app.js", ""), (.7, "sys", "  PostToolUse · run_e2e.py → npx playwright test", "Hook"),
                           (1.1, "bad", "  E2E 테스트 실패 — F5 · 삭제하면 사라짐", "exit 2"),
                           (1.5, "dot", "● 삭제 뒤 목록을 다시 불러오지 않음 · load() 추가", "판단"),
                           (1.9, "tool", "● Edit app/app.js", ""), (2.3, "done", "  PostToolUse · 8 passed → 통과", "")], sp,
                          head="Claude Code · 예", req="F5 삭제 버튼 고쳐 줘")
    return [
        light("실습 앱 · 팀 업무 협업 툴", '<div class="v3dA">' + _shot("team_board_start.webp", "http://127.0.0.1:8800 · 시작 버전")
              + '<div class="v3dK"><b>네 탭</b><span>할 일 보드 · 회의록 · 캘린더 · 팀 채널</span>'
                '<b>데이터 한 곳</b><span>data/board.db · 화면과 MCP 가 같이 씀</span>'
                '<b>아직 없음</b><span class="ng">F4 기한 지남 · F5 상태 변경 · 삭제</span></div></div>'
              + note("mock 데이터", "회의록 3 · 일정 6 · 채널 메시지 9 · 할 일 6 · 회의록 실습과 같은 팀"), T),
        light("실습 앱 폴더", code("labs/team_board", esc(TREE))
              + note("실행", "<code>python3 server.py</code> → 브라우저 · Claude Code 를 이 폴더에서 켜면 MCP 서버 연결을 묻는다"), T),
        light("MCP로 DB 보기", '<div class="v3dT">' + mcp_term + '<div class="v3dK"><b>읽기 7</b><span>list_tasks · get_task · overdue_tasks<br/>'
              'list_meetings · get_meeting<br/>list_events · list_messages</span><b>쓰기 4</b><span>add_task · update_task_status<br/>'
              '<em>delete_task · update_meeting</em> ← 7장 Hook 으로 막을 도구</span></div></div>', T),
        light("MCP 서버 테스트", '<div class="v3dT">' + test_term + '<div class="v3dK"><b>테스트가 하는 일</b><span>mcp_server.py 를 직접 띄움</span>'
              '<span>initialize → tools/list → tools/call</span><span>임시 DB 로 · 실제 데이터는 그대로</span></div></div>', T),
        lab("3", "직접 만들기 · 팀 업무 협업 툴", T, "빈 기능을 만들고, 테스트 · Skill · Hook · Agent 로 하네스를 직접 붙인다",
            ["둘러보기 · MCP 테스트 실행", "F4 · F5 개발 요청", "완료 기준을 E2E 테스트로", "테스트 절차를 Skill 로", "고칠 때마다 E2E · Hook",
             "고치지 않는 검토 Agent"],
            ["E2E 8개 통과", ".claude/ 에 Skill · Hook · Agent"], files="labs/team_board"),
        light("빈 기능 · F4 · F5", '<div class="v3dB">' + _shot("team_board_start_cols.webp", "시작 버전 · 기한이 지나도 표시 없음")
              + _shot("team_board_done_cols.webp", "F4 · F5 만든 뒤 · 11/16 · 11/20 빨간 테두리 · 기한 지남", "ok") + "</div>"
              + note("요청에 들어갈 것", "개발계획.md F4 · F5 · 완료 기준 · 서버 PATCH · DELETE 도 함께"), T),
        light("E2E 테스트", f'<div class="v3dB">{e2e_fail}{e2e_ok}</div>'
              + note("E2E", "브라우저를 직접 띄워 완료 기준대로 눌러 봄 · 테스트용 DB 로 따로"), T),
        light("테스트 Skill", '<div class="v3dT">' + code(".claude/skills/e2e-test/SKILL.md · 앞부분", esc(_read("dot_claude/skills/e2e-test/SKILL.md", 0, 10)))
              + '<div class="v3dK"><b>description</b><span>「테스트 돌려 줘」 「고친 거 확인해 줘」에 Claude 가 꺼냄</span>'
                '<b>하지 않는 것</b><span class="ng">통과시키려고 기대 결과 바꾸기</span></div></div>', T),
        light("고칠 때마다 E2E · Hook", '<div class="v3dB">' + code(".claude/settings.json · PostToolUse", esc(
            '"PostToolUse": [{\n  "matcher": "Edit|Write",\n  "hooks": [{"type": "command",\n    "command": "python3 .claude/hooks/run_e2e.py"}]\n}]'))
              + hook_term + "</div>" + note("Skill 과 차이", "Skill 은 Claude 가 꺼낼 때만 · Hook 은 고칠 때마다 반드시"), T),
        light("검토 Agent", '<div class="v3dT">' + code(".claude/agents/code-reviewer.md", esc(_read("dot_claude/agents/code-reviewer.md")))
              + '<div class="v3dK"><b>도구</b><span>Read · Grep · Glob 만 · 고치지 못함</span><b>따로 컨텍스트</b><span>만든 Agent ≠ 검토하는 Agent</span></div></div>', T),
        light("완성된 .claude 폴더", code("labs/team_board", esc(DONE_TREE))
              + note("다음", "같은 툴로 업무 실습 · 회의록 → 할 일 Skill · 회의록 보호 Hook · 대조 Agent"), T),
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
  .v3dK .ng,.v3dK em{color:#C0392B; font-style:normal; font-weight:700;}
"""
