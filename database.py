
import os
import sqlite3
from datetime import datetime
from settings import DB_PATH, TOP_N

class Database:
    def __init__(self, path=DB_PATH):
        self.path = path
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        self.conn = sqlite3.connect(self.path)
        self.conn.row_factory = sqlite3.Row
        self._init()

    def _init(self):
        cur = self.conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS runs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                time_seconds INTEGER NOT NULL,
                boars_killed INTEGER NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        self.conn.commit()

    def insert_run(self, name, time_seconds, boars_killed):
        name = (name or "AAAA").upper()[:4].ljust(4, "A")
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO runs (name, time_seconds, boars_killed, created_at) VALUES (?, ?, ?, ?)",
            (name, int(time_seconds), int(boars_killed), datetime.now().isoformat(timespec="seconds"))
        )
        self.conn.commit()

    def top_n(self, n=TOP_N):
        cur = self.conn.cursor()
        cur.execute("""
            SELECT name, time_seconds, boars_killed, created_at
            FROM runs
            ORDER BY boars_killed DESC, time_seconds DESC
            LIMIT ?
        """, (n,))
        return list(cur.fetchall())

    def record_kills(self):
        cur = self.conn.cursor()
        cur.execute("SELECT MAX(boars_killed) AS m FROM runs")
        r = cur.fetchone()
        return int(r["m"]) if r and r["m"] is not None else 0
