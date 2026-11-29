"""PostToolUse Hook — out/ 에 저장한 표에 "근거" 열이 없으면 Claude 에게 돌려보낸다 (5-2 예시 답).

settings.json 등록 예
  "PostToolUse": [{"matcher": "Write|Edit", "hooks": [{"type": "command", "command": "python3 .claude/hooks/check_table.py"}]}]
"""
import json
import sys
from pathlib import Path

e = json.load(sys.stdin)
path = ((e.get("tool_input") or {}).get("file_path", "")).replace("\\", "/")
if "/out/" in path and path.endswith(".md") and Path(path).exists():
    heads = [l for l in Path(path).read_text(encoding="utf-8").splitlines() if l.startswith("|") and "---" not in l][:1]
    if heads and "근거" not in heads[0]:
        print(json.dumps({"decision": "block", "reason": "표에 근거 열이 없음 · 줄마다 원문 한 줄을 근거로 붙여 다시 저장"},
                         ensure_ascii=False))
sys.exit(0)
