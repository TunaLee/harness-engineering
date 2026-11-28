"""MCP 서버 테스트 예제 — mcp_server.py 를 실제로 띄워 MCP 순서(initialize → tools/list → tools/call)대로 말을 걸어 본다.

    python3 tests/mcp/test_mcp_server.py          (Windows 는 python)

테스트용 DB 를 임시 폴더에 새로 만들어 쓴다 (BOARD_DB) → 실제 data/board.db 는 건드리지 않음.
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class MCP:
    """mcp_server.py 를 자식 프로세스로 띄우고 한 줄씩 JSON-RPC 를 주고받는다."""

    def __init__(self, db):
        env = {**os.environ, "BOARD_DB": str(db), "PYTHONIOENCODING": "utf-8"}
        self.p = subprocess.Popen([sys.executable, str(ROOT / "mcp_server.py")], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  text=True, encoding="utf-8", env=env)
        self.n = 0

    def ask(self, method, params=None):
        self.n += 1
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": self.n, "method": method, "params": params or {}}) + "\n")
        self.p.stdin.flush()
        return json.loads(self.p.stdout.readline())

    def tool(self, name, **args):
        r = self.ask("tools/call", {"name": name, "arguments": args})["result"]
        text = r["content"][0]["text"]
        return r, (text if r.get("isError") else json.loads(text))

    def close(self):
        self.p.stdin.close()
        self.p.wait(timeout=5)


class TestTeamBoardMCP(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.m = MCP(Path(cls.tmp.name) / "test.db")
        cls.init = cls.m.ask("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "test", "version": "0"}})

    @classmethod
    def tearDownClass(cls):
        cls.m.close()
        cls.tmp.cleanup()

    def test_01_서버_이름(self):
        self.assertEqual(self.init["result"]["serverInfo"]["name"], "team-board")

    def test_02_도구_목록(self):
        names = {t["name"] for t in self.m.ask("tools/list")["result"]["tools"]}
        self.assertTrue({"list_tasks", "get_meeting", "list_events", "list_messages", "update_meeting"} <= names)

    def test_03_할_일_전체(self):
        _, data = self.m.tool("list_tasks")
        self.assertEqual(len(data), 6)

    def test_04_담당자로_거르기(self):
        _, data = self.m.tool("list_tasks", owner="이준호")
        self.assertEqual({t["title"] for t in data}, {"보안팀 미팅 잡기", "인증 방식 비교표"})

    def test_05_기한_지남_날짜_기준(self):
        _, data = self.m.tool("overdue_tasks", today="2026-11-17")
        self.assertEqual({t["title"] for t in data}, {"프로모션 고객센터 안내문", "예산 증액안 승인 받기"})

    def test_06_회의록_원본(self):
        _, ms = self.m.tool("list_meetings")
        self.assertEqual([m["date"] for m in ms], ["2026-11-03", "2026-11-05", "2026-11-10"])
        _, body = self.m.tool("get_meeting", id=3)
        self.assertIn("언제까지인지 정하지 않음", body["body"])

    def test_07_캘린더_기간(self):
        _, ev = self.m.tool("list_events", **{"from": "2026-11-17", "to": "2026-11-17"})
        self.assertEqual([e["title"] for e in ev], ["주간 회의", "프로모션 1일차 점검", "1:1"])

    def test_08_채널_하루(self):
        _, msg = self.m.tool("list_messages", date="2026-11-12")
        self.assertEqual(len(msg), 6)

    def test_09_할_일_추가_후_조회(self):
        _, t = self.m.tool("add_task", title="보안 교육 신청", owner="박서연", due="2026-11-19")
        _, again = self.m.tool("get_task", id=t["id"])
        self.assertEqual((again["title"], again["status"]), ("보안 교육 신청", "할 일"))

    def test_10_없는_번호는_오류로(self):
        r, text = self.m.tool("get_task", id=999)
        self.assertTrue(r["isError"])
        self.assertIn("없는", text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
