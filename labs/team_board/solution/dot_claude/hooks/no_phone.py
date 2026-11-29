"""PreToolUse Hook — out/ 에 저장하는 내용에 전화번호가 있으면 거부한다 (5-2 예시 답).

settings.json 등록 예
  "PreToolUse": [{"matcher": "Write|Edit", "hooks": [{"type": "command", "command": "python3 .claude/hooks/no_phone.py"}]}]
"""
import json
import re
import sys

e = json.load(sys.stdin)
inp = e.get("tool_input") or {}
path = inp.get("file_path", "").replace("\\", "/")
text = inp.get("content", "") + inp.get("new_string", "")

if "/out/" in path and re.search(r"01[016789]-?\d{3,4}-?\d{4}", text):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                             "permissionDecisionReason": "결과에 전화번호가 있음 · 개인정보는 옮기지 않는다 · 번호를 빼고 다시 저장"}},
                     ensure_ascii=False))
sys.exit(0)
