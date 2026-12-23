"""SQLite store for test run results, so runs can be analysed with SQL."""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "results.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS test_runs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    started_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS test_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    run_id INTEGER NOT NULL REFERENCES test_runs(id),
    test_name TEXT NOT NULL,
    outcome TEXT NOT NULL CHECK (outcome IN ('passed', 'failed', 'skipped')),
    duration_sec REAL NOT NULL
);
"""


def connect(path=DB_PATH):
    conn = sqlite3.connect(path)
    conn.executescript(SCHEMA)
    return conn


def start_run(conn):
    cur = conn.execute("INSERT INTO test_runs DEFAULT VALUES")
    conn.commit()
    return cur.lastrowid


def record_result(conn, run_id, test_name, outcome, duration_sec):
    conn.execute(
        "INSERT INTO test_results (run_id, test_name, outcome, duration_sec) VALUES (?, ?, ?, ?)",
        (run_id, test_name, outcome, duration_sec),
    )
    conn.commit()
