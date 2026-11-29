"""PreToolUse Hook — 할 일을 "완료"로 바꿀 때만 사람에게 확인한다 (5-2 예시 답).

settings.json 등록 예
  "PreToolUse": [{"matcher": "mcp__team-board__update_task_status", "hooks": [{"type": "command", "command": "python3 .claude/hooks/done_ask.py"}]}]
"""
import json
import sys

e = json.load(sys.stdin)
if (e.get("tool_input") or {}).get("status") == "완료":
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask",
                                             "permissionDecisionReason": "완료 처리는 담당자가 확인한 뒤에"}}, ensure_ascii=False))
sys.exit(0)
