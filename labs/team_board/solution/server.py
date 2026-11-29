"""팀 업무 협업 툴 서버 (강사용 완성본) — 할 일 보드 · 회의록 · 캘린더 · 팀 채널. 파이썬 표준 라이브러리 + SQLite · 설치할 것 없음.

    python3 server.py          # http://127.0.0.1:8800 · 끄려면 Ctrl+C  (Windows 는 python)

데이터는 data/board.db 하나 (처음 켤 때 seed.py 의 mock 데이터로 만듦 · 지우고 다시 켜면 처음 상태).

API
    GET    /api/tasks · /api/meetings · /api/meetings/<id> · /api/events · /api/messages
    POST   /api/tasks               {"title", "owner", "due"}   새 할 일 · 상태는 할 일
    PATCH  /api/tasks/<id>          {"status"}                  상태 바꾸기
    DELETE /api/tasks/<id>                                      삭제      
"""
import os
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import seed
from store import db, rows

APP = Path(__file__).resolve().parent / "app"
PORT = int(os.environ.get("BOARD_PORT", "8800"))   # E2E 테스트는 8801
LISTS = {"/api/tasks": "select * from tasks order by id", "/api/meetings": "select id, date, title, attendees from meetings order by date",
         "/api/events": "select * from events order by date, start", "/api/messages": "select * from messages order by date, time"}


class H(BaseHTTPRequestHandler):
    def _send(self, code, body=b"", ctype="application/json; charset=utf-8"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _json(self, code, obj):
        self._send(code, json.dumps(obj, ensure_ascii=False).encode("utf-8"))

    def _body(self):
        n = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(n) or b"{}")

    def _id(self, kind):
        parts = self.path.strip("/").split("?")[0].split("/")
        return int(parts[2]) if len(parts) == 3 and parts[:2] == ["api", kind] and parts[2].isdigit() else None

    def do_GET(self):
        path = self.path.split("?")[0]
        if path in LISTS:
            return self._json(200, rows(LISTS[path]))
        if (i := self._id("meetings")) is not None:
            r = rows("select * from meetings where id = ?", (i,))
            return self._json(200, r[0]) if r else self._json(404, {"error": "없는 회의록"})
        name = "index.html" if path in ("/", "") else path.lstrip("/")
        f = (APP / name).resolve()
        if APP in f.parents and f.is_file():
            ctype = {".html": "text/html", ".css": "text/css", ".js": "text/javascript"}.get(f.suffix, "text/plain")
            return self._send(200, f.read_bytes(), ctype + "; charset=utf-8")
        self._json(404, {"error": "없는 주소"})

    def do_POST(self):
        if self.path != "/api/tasks":
            return self._json(404, {"error": "없는 주소"})
        t = self._body()
        title, owner, due = (t.get("title") or "").strip(), t.get("owner"), t.get("due") or ""
        if not title or owner not in seed.TEAM:
            return self._json(400, {"error": "할 일 · 담당자를 확인"})
        con = db()
        with con:
            cur = con.execute("insert into tasks (title, owner, due, source) values (?, ?, ?, '보드')", (title, owner, due))
        self._json(201, rows("select * from tasks where id = ?", (cur.lastrowid,))[0])

    # F5 상태 변경 · 삭제
    def do_PATCH(self):
        i, st = self._id("tasks"), self._body().get("status")
        if i is None or st not in ("할 일", "진행 중", "완료"):
            return self._json(400, {"error": "번호 · 상태를 확인"})
        con = db()
        with con:
            n = con.execute("update tasks set status = ? where id = ?", (st, i)).rowcount
        return self._json(200, rows("select * from tasks where id = ?", (i,))[0]) if n else self._json(404, {"error": "없는 할 일"})

    def do_DELETE(self):
        i = self._id("tasks")
        con = db()
        with con:
            n = con.execute("delete from tasks where id = ?", (i,)).rowcount if i is not None else 0
        return self._send(204) if n else self._json(404, {"error": "없는 할 일"})

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    db().close()
    print(f"팀 업무 협업 툴 · http://127.0.0.1:{PORT}")
    ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
