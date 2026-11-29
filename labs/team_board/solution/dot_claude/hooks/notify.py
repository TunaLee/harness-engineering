"""Stop Hook — Claude 의 응답이 끝나면 소리 · 알림을 한 번 낸다 (5-2 예시 답).

settings.json 등록 예
  "Stop": [{"hooks": [{"type": "command", "command": "python3 .claude/hooks/notify.py"}]}]
"""
import subprocess
import sys

if sys.platform == "darwin":
    subprocess.run(["osascript", "-e", 'display notification "작업이 끝났습니다" with title "Claude Code"'], check=False)
elif sys.platform == "win32":
    import winsound
    winsound.MessageBeep()
else:
    print("\a", end="", file=sys.stderr)
sys.exit(0)
