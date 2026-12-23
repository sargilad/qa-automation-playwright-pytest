# qa-automation-playwright-pytest

Small QA automation project: **Python + pytest + Playwright + SQL**.

- `tests/ui` – browser tests against https://www.saucedemo.com (Page Object pattern, `pages/`)
- `tests/db` – SQL validation of stored test results (SQLite)
- `conftest.py` – records every test outcome into `results.db`
- `reports/report.html` – HTML report of each run

## Run
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
pytest                 # everything
pytest -m db           # SQL tests only (no browser)
pytest -m ui --headed  # UI tests with a visible browser
```

## Roadmap
1. UI login tests + results database (this step)
2. Inventory/cart/checkout tests
3. API tests with `requests`
4. GitHub Actions CI
