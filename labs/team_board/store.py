"""DB 한 곳 — data/board.db (SQLite). server.py · mcp_server.py(3장 실습에서 만듦) 가 같이 쓴다. 처음 열 때 seed.py 의 mock 데이터를 넣는다."""
import os
import sqlite3
from pathlib import Path

import seed

DB = Path(os.environ.get("BOARD_DB") or Path(__file__).resolve().parent / "data" / "board.db")   # 테스트는 BOARD_DB 로 따로
SCHEMA = """
create table tasks (id integer primary key, title text not null, owner text not null, due text not null default '',
                    status text not null default '할 일', source text not null default '');
create table meetings (id integer primary key, date text, title text, attendees text, body text);
create table events (id integer primary key, date text, start text, end text, title text, attendees text, place text);
create table messages (id integer primary key, channel text, date text, time text, author text, text text);
"""


def db():
    first = not DB.exists()
    DB.parent.mkdir(exist_ok=True)
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    if first:
        con.executescript(SCHEMA)
        con.executemany("insert into tasks (title, owner, due, status, source) values (?, ?, ?, ?, ?)", seed.TASKS)
        con.executemany("insert into meetings (date, title, attendees, body) values (?, ?, ?, ?)", seed.MEETINGS)
        con.executemany("insert into events (date, start, end, title, attendees, place) values (?, ?, ?, ?, ?, ?)", seed.EVENTS)
        con.executemany("insert into messages (channel, date, time, author, text) values (?, ?, ?, ?, ?)", seed.MESSAGES)
        con.commit()
    return con


def rows(sql, args=()):
    con = db()
    try:
        return [dict(r) for r in con.execute(sql, args)]
    finally:
        con.close()
