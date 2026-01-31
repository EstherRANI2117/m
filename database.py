import sqlite3

def get_db():
    conn = sqlite3.connect("museekho.db",timeout=20)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    return conn

