"""Records every test outcome into results.db (SQLite)."""
import pytest

from utils import db

_state = {}


def pytest_sessionstart(session):
    conn = db.connect()
    _state["conn"] = conn
    _state["run_id"] = db.start_run(conn)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" or (report.when == "setup" and report.skipped):
        db.record_result(
            _state["conn"], _state["run_id"], item.nodeid, report.outcome, report.duration
        )


def pytest_sessionfinish(session):
    conn = _state.get("conn")
    if conn:
        conn.close()
