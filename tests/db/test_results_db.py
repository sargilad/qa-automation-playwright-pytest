"""SQL validation of stored results (runs offline, no browser needed)."""
import pytest

from utils import db

pytestmark = pytest.mark.db


@pytest.fixture
def conn(tmp_path):
    c = db.connect(tmp_path / "test.db")
    yield c
    c.close()


def _seed(conn):
    run = db.start_run(conn)
    db.record_result(conn, run, "tests/a.py::t1", "passed", 1.2)
    db.record_result(conn, run, "tests/a.py::t2", "failed", 0.8)
    db.record_result(conn, run, "tests/a.py::t3", "passed", 2.0)
    return run


def test_counts_by_outcome(conn):
    run = _seed(conn)
    rows = conn.execute(
        "SELECT outcome, COUNT(*) FROM test_results WHERE run_id = ? GROUP BY outcome ORDER BY outcome",
        (run,),
    ).fetchall()
    assert rows == [("failed", 1), ("passed", 2)]


def test_slowest_test_is_found_by_query(conn):
    run = _seed(conn)
    name, = conn.execute(
        "SELECT test_name FROM test_results WHERE run_id = ? ORDER BY duration_sec DESC LIMIT 1",
        (run,),
    ).fetchone()
    assert name == "tests/a.py::t3"


def test_invalid_outcome_is_rejected(conn):
    import sqlite3

    run = db.start_run(conn)
    with pytest.raises(sqlite3.IntegrityError):
        db.record_result(conn, run, "tests/a.py::t1", "unknown", 1.0)
