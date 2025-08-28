
import sqlite3, pathlib, time
from typing import List, Tuple, Optional

class Memory:
    def __init__(self, db_path: str):
        self.db_path = str(db_path)
        self._ensure()

    def _ensure(self):
        con = sqlite3.connect(self.db_path)
        cur = con.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, ts REAL, text TEXT)")
        cur.execute("CREATE TABLE IF NOT EXISTS kv (k TEXT PRIMARY KEY, v TEXT)")
        con.commit(); con.close()

    def remember(self, text: str):
        con = sqlite3.connect(self.db_path)
        cur = con.cursor()
        cur.execute("INSERT INTO notes (ts, text) VALUES (?, ?)", (time.time(), text))
        con.commit(); con.close()

    def forget(self, query: str) -> int:
        con = sqlite3.connect(self.db_path)
        cur = con.cursor()
        cur.execute("DELETE FROM notes WHERE text LIKE ?", (f"%{query}%",))
        n = cur.rowcount
        con.commit(); con.close()
        return n

    def list(self, limit: int=50) -> List[Tuple[int, float, str]]:
        con = sqlite3.connect(self.db_path)
        cur = con.cursor()
        cur.execute("SELECT id, ts, text FROM notes ORDER BY ts DESC LIMIT ?", (limit,))
        rows = cur.fetchall(); con.close()
        return rows

    def set(self, k: str, v: str):
        con = sqlite3.connect(self.db_path)
        cur = con.cursor()
        cur.execute("INSERT INTO kv(k,v) VALUES(?,?) ON CONFLICT(k) DO UPDATE SET v=excluded.v", (k,v))
        con.commit(); con.close()

    def get(self, k: str) -> Optional[str]:
        con = sqlite3.connect(self.db_path)
        cur = con.cursor()
        cur.execute("SELECT v FROM kv WHERE k=?", (k,))
        row = cur.fetchone(); con.close()
        return row[0] if row else None
