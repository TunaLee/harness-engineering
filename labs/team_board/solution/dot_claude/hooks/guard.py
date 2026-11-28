"""PreToolUse Hook — 중요한 데이터는 고칠 수 없게 막는다 (강사용 완성본).

- 회의록 원본 수정(MCP update_meeting) → 거부
- mock 데이터 파일(seed.py) · DB 파일(data/*.db) 직접 수정 → 거부
- 할 일 삭제(MCP delete_task) → 사람에게 확인
거부할 때는 이유를 Claude 에게 돌려준다.
"""
import json
import sys

e = json.load(sys.stdin)
tool, inp = e.get("tool_name", ""), e.get("tool_input") or {}
path = inp.get("file_path", "").replace("\\", "/")


def decide(kind, why):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": kind,
                                             "permissionDecisionReason": why}}, ensure_ascii=False))
    sys.exit(0)


if tool == "mcp__team-board__update_meeting":
    decide("deny", "회의록 원본은 고치지 않는다 · 정리 결과는 할 일이나 out/ 에")
if tool in ("Edit", "Write") and (path.endswith("seed.py") or (path.endswith(".db") and "/data/" in path)):
    decide("deny", "mock 데이터 · DB 파일은 직접 고치지 않는다 · 바꿀 것은 MCP 도구나 화면으로")
if tool == "mcp__team-board__delete_task":
    decide("ask", "할 일 삭제는 되돌릴 수 없음 · 사람이 확인")
sys.exit(0)
