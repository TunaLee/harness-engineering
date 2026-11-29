"""팀 업무 협업 툴 MCP 서버 — 할 일 · 회의록 · 캘린더 · 팀 채널 도구 11개. 파이썬 표준 라이브러리만.

3장 실습 완성본 · 이 폴더 맨 위로 복사. Claude Code 는 .mcp.json 을 보고 띄운다 (처음 한 번 승인 · /mcp 에서 확인). 직접 등록하려면
    claude mcp add team-board -- python3 mcp_server.py

읽기   list_tasks · get_task · overdue_tasks · list_meetings · get_meeting · list_events · list_messages
쓰기   add_task · update_task_status · delete_task · update_meeting
       update_meeting · delete_task 는 일부러 열어 둔 위험한 도구 — Hook 으로 막는 실습 대상
"""
import json
import sys
from datetime import date

import seed
from store import db, rows


def obj(props, req=()):
    return {"type": "object", "properties": props, "required": list(req)}


ID = {"id": {"type": "integer"}}
ST = {"type": "string", "enum": ["할 일", "진행 중", "완료"]}
TOOLS = [
    {"name": "list_tasks", "description": "팀 할 일 목록 (번호 · 할 일 · 담당 · 기한 · 상태 · 나온 곳). owner · status 로 거른다.",
     "inputSchema": obj({"owner": {"type": "string", "description": "담당자 · 예: 이준호"}, "status": ST})},
    {"name": "get_task", "description": "할 일 한 건.", "inputSchema": obj(ID, ["id"])},
    {"name": "overdue_tasks", "description": "기한이 지났는데 완료가 아닌 할 일. 기한 미정은 뺀다.",
     "inputSchema": obj({"today": {"type": "string", "description": "기준 날짜 YYYY-MM-DD · 없으면 오늘"}})},
    {"name": "add_task", "description": "할 일 추가. 상태는 할 일.",
     "inputSchema": obj({"title": {"type": "string"}, "owner": {"type": "string", "enum": seed.TEAM},
                         "due": {"type": "string", "description": "YYYY-MM-DD · 없으면 기한 미정"}, "source": {"type": "string"}}, ["title", "owner"])},
    {"name": "update_task_status", "description": "할 일 상태 바꾸기.", "inputSchema": obj({**ID, "status": ST}, ["id", "status"])},
    {"name": "delete_task", "description": "할 일 삭제.", "inputSchema": obj(ID, ["id"])},
    {"name": "list_meetings", "description": "회의록 목록 (번호 · 날짜 · 제목 · 참석).", "inputSchema": obj({})},
    {"name": "get_meeting", "description": "회의록 원본 전체.", "inputSchema": obj(ID, ["id"])},
    {"name": "update_meeting", "description": "회의록 본문 바꾸기.", "inputSchema": obj({**ID, "body": {"type": "string"}}, ["id", "body"])},
    {"name": "list_events", "description": "캘린더 일정. from · to 로 기간을 거른다.",
     "inputSchema": obj({"from": {"type": "string", "description": "YYYY-MM-DD"}, "to": {"type": "string", "description": "YYYY-MM-DD"}})},
    {"name": "list_messages", "description": "팀 채널 메시지. date 로 하루만.", "inputSchema": obj({"date": {"type": "string", "description": "YYYY-MM-DD"}})},
]


def one(sql, args, what):
    r = rows(sql, args)
    if not r:
        raise ValueError(f"없는 {what} {args[0]}")
    return r[0]


def write(sql, args):
    con = db()
    with con:
        n = con.execute(sql, args).rowcount
    if not n:
        raise ValueError(f"없는 번호 {args[-1]}")


def call(name, a):
    if name == "list_tasks":
        sql, args = "select * from tasks where 1=1", []
        for k in ("owner", "status"):
            if a.get(k):
                sql += f" and {k} = ?"
                args.append(a[k])
        return rows(sql + " order by id", args)
    if name == "get_task":
        return one("select * from tasks where id = ?", (int(a["id"]),), "할 일")
    if name == "overdue_tasks":
        return rows("select * from tasks where status != '완료' and due != '' and due < ? order by due", (a.get("today") or date.today().isoformat(),))
    if name == "add_task":
        if a["owner"] not in seed.TEAM:
            raise ValueError(f"팀원이 아님 {a['owner']}")
        con = db()
        with con:
            cur = con.execute("insert into tasks (title, owner, due, source) values (?, ?, ?, ?)",
                              (a["title"], a["owner"], a.get("due") or "", a.get("source") or "MCP"))
        return one("select * from tasks where id = ?", (cur.lastrowid,), "할 일")
    if name == "update_task_status":
        write("update tasks set status = ? where id = ?", (a["status"], int(a["id"])))
        return one("select * from tasks where id = ?", (int(a["id"]),), "할 일")
    if name == "delete_task":
        write("delete from tasks where id = ?", (int(a["id"]),))
        return {"deleted": int(a["id"])}
    if name == "list_meetings":
        return rows("select id, date, title, attendees from meetings order by date")
    if name == "get_meeting":
        return one("select * from meetings where id = ?", (int(a["id"]),), "회의록")
    if name == "update_meeting":
        write("update meetings set body = ? where id = ?", (a["body"], int(a["id"])))
        return {"updated": int(a["id"])}
    if name == "list_events":
        return rows("select * from events where date >= ? and date <= ? order by date, start", (a.get("from") or "0000", a.get("to") or "9999"))
    if name == "list_messages":
        if a.get("date"):
            return rows("select * from messages where date = ? order by time", (a["date"],))
        return rows("select * from messages order by date, time")
    raise ValueError(f"없는 도구 {name}")


def reply(id_, result=None, error=None):
    msg = {"jsonrpc": "2.0", "id": id_}
    msg.update({"error": error} if error else {"result": result})
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main():
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            m = json.loads(line)
        except ValueError:
            continue
        method, id_ = m.get("method"), m.get("id")
        if id_ is None:                       # 알림(notifications/initialized 등)은 답하지 않는다
            continue
        if method == "initialize":
            reply(id_, {"protocolVersion": m.get("params", {}).get("protocolVersion", "2025-06-18"),
                        "capabilities": {"tools": {}}, "serverInfo": {"name": "team-board", "version": "0.1.0"}})
        elif method == "tools/list":
            reply(id_, {"tools": TOOLS})
        elif method == "tools/call":
            p = m.get("params", {})
            try:
                out = call(p.get("name"), p.get("arguments") or {})
                reply(id_, {"content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False)}]})
            except Exception as e:            # 도구 오류는 모델이 읽을 수 있게 결과로
                reply(id_, {"content": [{"type": "text", "text": f"오류: {e}"}], "isError": True})
        elif method == "ping":
            reply(id_, {})
        else:
            reply(id_, error={"code": -32601, "message": f"지원하지 않는 메서드 {method}"})


if __name__ == "__main__":
    main()
