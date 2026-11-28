"""PostToolUse Hook — app/ · server.py 를 고칠 때마다 E2E 테스트를 자동으로 돌린다 (강사용 완성본).

통과하면 조용히 넘어가고, 실패하면 exit 2 + 실패 요약을 stderr 로 → Claude 가 읽고 다시 고친다.
테스트는 8800 포트에 서버를 따로 띄우므로, 개발용 서버를 켜 둔 채면 먼저 꺼야 한다.
"""
import json
import subprocess
import sys

event = json.load(sys.stdin)
path = (event.get("tool_input") or {}).get("file_path", "").replace("\\", "/")
if "/app/" not in path and not path.endswith("server.py"):
    sys.exit(0)                                   # 화면 · 서버 코드가 아니면 넘어감

npx = "npx.cmd" if sys.platform == "win32" else "npx"
r = subprocess.run([npx, "playwright", "test", "--reporter=line"], capture_output=True, text=True, encoding="utf-8", timeout=180)
if r.returncode == 0:
    sys.exit(0)
fails = [l.strip(" ─") for l in r.stdout.splitlines() if "›" in l and "──" in l and "\x1b" not in l]   # 끝 요약의 실패한 테스트 이름
print("E2E 테스트 실패 — 고친 뒤 다시 확인해야 함\n" + "\n".join(fails or r.stdout.splitlines()[-15:]), file=sys.stderr)
sys.exit(2)
